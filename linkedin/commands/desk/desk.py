#!/usr/bin/env python3
"""The comment desk: today's posts to comment on, the comments the person approves posted through their own Zernio
account, the report, the replies they paste by hand, and the LinkedIn Today page. Python 3 standard library only.

    python3 desk.py fetch                      posts from the pool and the topics (ScrapeCreators key) -> candidates.json
    python3 desk.py pick [CANDIDATES]          the day's posts, best first, each skip with why (no network)
    python3 desk.py offers                     each offer's link must answer 200 before the round is shown
    python3 desk.py add ITEMS.json             the drafted comments and replies, checked, into today's list
    python3 desk.py queue [--hours 2]          the posting plan: one comment about every 12 minutes, never under 8
    python3 desk.py post [--dry-run]           post the queue through Zernio, stopping at the first warning
    python3 desk.py stop | resume              stop the queue before its next comment, or let it go on
    python3 desk.py report                     every comment's link and time, and the totals
    python3 desk.py done "1-5"                 what they posted or pasted by hand, into the people file
    python3 desk.py accounts                   their Zernio accounts, to choose the LinkedIn one once
    python3 desk.py page                       the LinkedIn Today page, built from the history

Everything lives in the desk folder (default `linkedin/desk`, or --dir): desk.json (settings), history.json (the last
8 days, the page's only source), queue.json, candidates.json, pool.json and STOP. Keys are read from the environment
variables desk.json names, never printed and never written to a file.

The rules it keeps (Brian, 12-07): nothing posts without the person's word for that day's batch; LinkedIn's official
API through their own Zernio account only, never a browser or their login; the first warning, 4xx or 429 stops the
whole queue until they say resume, and the daily cap goes back to 10; a timeout is unknown, never posted twice.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.dont_write_bytecode = True        # never leave a __pycache__ in the skill's own folder
sys.path.insert(0, str(Path(__file__).resolve().parent))
import today_page  # noqa: E402  (the shared design, beside this file)

ZERNIO = "https://zernio.com/api/v1"
SCRAPE = "https://api.scrapecreators.com/v1/linkedin"
DAYS_KEPT = 8
TITLE = "LinkedIn Today"
MAX_CHARS = 1250                       # LinkedIn's comment limit
MAX_OFFERS = 3                         # of the day's comments, at most
MIN_GAP_MIN = 8                        # never closer than this
AUTHOR_DAYS = 7                        # never the same author within 7 days of the last comment
MAX_POST_COMMENTS = 500                # a new comment under more than this is buried
FRESH_HOURS = 48
CAPS = (10, 15, 20)                    # comments a day in week 1, week 2, from week 3, each after 7 days with no warning
URN = re.compile(r"^urn:li:(share|ugcPost):\d+$")
WARN = re.compile(r"warn|restrict|spam|suspend", re.I)
SKIP = re.compile(r"\b(hiring|we'?re hiring|job opening|apply now|rest in peace|passed away|funeral|diagnos|"
                  r"cancer|election|giveaway|comment \S+ (to|and) (get|receive)|sponsored)\b", re.I)
DEFAULTS = {"people_file": "linkedin/people.json", "zernio_key_env": "ZERNIO_API_KEY", "account_id": "",
            "scrapecreators_key_env": "SCRAPECREATORS_API_KEY", "topics": [], "offers": [], "me": "",
            "round": {"count": 10, "hours": 2}, "time_zone": "UTC", "today_page_url": "",
            "governor": {"first_day": "", "last_warning": ""}}


# ── files ────────────────────────────────────────────────────────────────────────────────────────────────────────────
def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def save(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)                  # a crash never leaves half a file


def settings(folder: Path) -> dict:
    cfg = {**DEFAULTS, **load(folder / "desk.json", {})}
    cfg["governor"] = {**DEFAULTS["governor"], **cfg.get("governor", {})}
    return cfg


def zone(cfg: dict):
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(cfg.get("time_zone") or "UTC")
    except Exception:
        return timezone.utc


def now(cfg: dict) -> datetime:
    return datetime.now(zone(cfg))


def key(name: str) -> str:
    import os
    return os.environ.get(name or "", "")


# ── the network, in one place ────────────────────────────────────────────────────────────────────────────────────────
def _urlopen(req, timeout):            # the tests replace this; nothing else touches the network
    return urllib.request.urlopen(req, timeout=timeout)


def http(method: str, url: str, headers: dict, body: dict | None = None, timeout: int = 60) -> tuple[int, str]:
    """(status, text). A timeout or a broken connection raises TimeoutError: the result is unknown."""
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        resp = _urlopen(req, timeout)
        return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise TimeoutError(str(e)) from e


def scrape(path: str, cfg: dict, **query) -> dict:
    k = key(cfg["scrapecreators_key_env"])
    status, text = http("GET", f"{SCRAPE}/{path}?{urllib.parse.urlencode(query)}", {"x-api-key": k}, timeout=90)
    try:
        data = json.loads(text)
    except ValueError:
        data = {}
    return data if status == 200 else {"_error": status}


# ── finding posts ────────────────────────────────────────────────────────────────────────────────────────────────────
def vanity(url: str) -> str:
    m = re.search(r"linkedin\.com/(?:in|posts)/([^_/?#]+)", url or "")
    return m.group(1).lower() if m else ""


def profile_url(v: str) -> str:
    return f"https://www.linkedin.com/in/{v}" if v else ""


def _post(data: dict, url: str, source: str) -> dict:
    author = data.get("author") or {}
    author = author if isinstance(author, dict) else {"name": author}
    prof = author.get("url") or author.get("link") or ""
    return {"link": url, "urn": data.get("contentUrn") or "", "text": data.get("description") or "",
            "who": author.get("name") or "", "headline": author.get("headline") or "",
            "profile": profile_url(vanity(prof)), "comments": data.get("commentCount"),
            "published": data.get("datePublished") or "", "their_comments": [
                {"who": (c.get("author") if isinstance(c.get("author"), str) else (c.get("author") or {}).get("name", "")),
                 "text": c.get("text") or ""} for c in (data.get("comments") or []) if isinstance(c, dict)],
            "source": source}


def fetch(folder: Path, cfg: dict) -> dict:
    """Newest posts from the pool's creators and the topics. Needs the ScrapeCreators key; prints the credits left."""
    if not key(cfg["scrapecreators_key_env"]):
        return {"error": f"no ScrapeCreators key in ${cfg['scrapecreators_key_env']}: the posts are the ones the "
                         "person brings (a screenshot of their feed, or pasted posts); write those to "
                         "candidates.json yourself, and never search the web for posts"}
    pool = load(folder / "pool.json", [])
    urls, credits = [], None
    for c in [p for p in pool if p.get("tier") == "A"] + ([p for p in pool if p.get("tier") == "B"]
                                                          if now(cfg).weekday() == 0 else []):
        prof = scrape("profile", cfg, url=profile_url(c.get("vanity", "")))
        credits = prof.get("credits_remaining", credits)
        for p in (prof.get("recentPosts") or [])[:3]:
            urls.append((p.get("link") or p.get("url"), f"pool tier {c.get('tier')}"))
    for t in cfg.get("topics", []):
        found = scrape("search/posts", cfg, query=t)
        credits = found.get("credits_remaining", credits)
        for p in (found.get("posts") or [])[:6]:
            urls.append((p.get("url"), f"post about {t}"))
    seen, out = set(), []
    for url, why in urls:
        if not url or url in seen:
            continue
        seen.add(url)
        data = scrape("post", cfg, url=url)
        credits = data.get("credits_remaining", credits)
        if not data.get("_error"):
            out.append(_post(data, url, why))
    save(folder / "candidates.json", out)
    return {"candidates": len(out), "credits_remaining": credits}


def _age_hours(published: str, at: datetime) -> float:
    try:
        t = datetime.fromisoformat(published.replace("Z", "+00:00"))
        return (at - t).total_seconds() / 3600
    except (ValueError, AttributeError):
        return 1e9


def _last_commented(people: dict, profile: str) -> date | None:
    for p in people.get("people", []):
        if any(i.get("kind") == "linkedin" and str(i.get("value", "")).rstrip("/").lower() == profile.lower()
               for i in p.get("ids", [])):
            ds = [e["at"][:10] for e in p.get("events", []) if e.get("kind") in ("commented", "replied")
                  and e.get("channel") == "linkedin"]
            return date.fromisoformat(max(ds)) if ds else None
    return None


def pick(cands: list, people: dict, cfg: dict, history: dict, at: datetime, n: int = 10) -> dict:
    """The day's posts, best first, and every skip with why. No network."""
    opted = {str(o.get("value", "")).rstrip("/").lower() for o in people.get("opt_outs", [])}
    done_links = {i.get("link") for d in history.get("days", []) for i in d.get("items", [])}
    me = (cfg.get("me") or "").rstrip("/").lower()
    chosen, skipped, authors = [], [], set()
    for c in cands:
        prof = (c.get("profile") or "").rstrip("/").lower()
        last = _last_commented(people, prof) if prof else None
        why = None
        if c.get("link") in done_links:
            why = "already on the list"
        elif me and prof == me:
            why = "their own post"
        elif prof in opted or (c.get("link") or "").lower() in opted:
            why = "opted out"
        elif not (c.get("text") or "").strip():
            why = "the post's text could not be read"
        elif _age_hours(c.get("published", ""), at) > FRESH_HOURS:
            why = "older than 48 hours"
        elif (c.get("comments") or 0) > MAX_POST_COMMENTS:
            why = f"more than {MAX_POST_COMMENTS} comments: a new one is buried"
        elif SKIP.search(c.get("text") or ""):
            why = "a job post, grief, health, politics, a giveaway or bait"
        elif last and (at.date() - last).days < AUTHOR_DAYS:
            why = f"commented on them {last.isoformat()}, under {AUTHOR_DAYS} days ago"
        elif prof and prof in authors:
            why = "one post per author a day"
        elif c.get("urn") and not URN.match(c["urn"]):
            why = "no share or ugcPost URN, so it cannot be posted to"
        if why:
            skipped.append({"who": c.get("who"), "link": c.get("link"), "why": why})
            continue
        authors.add(prof)
        chosen.append(c)
    topic = re.compile(r"claude|\bskills?\b|chatgpt|\bgpts?\b|\bmcp\b|codex|cursor|agent", re.I)
    chosen.sort(key=lambda c: (not topic.search(c.get("text") or ""), not str(c.get("source", "")).startswith("pool"),
                               _age_hours(c.get("published", ""), at)))
    return {"date": at.date().isoformat(), "chosen": chosen[:n], "skipped": skipped}


def offers(cfg: dict) -> list:
    """Each offer's link must answer 200 before the round is shown; one that does not is left out and named."""
    out = []
    for o in cfg.get("offers", []):
        try:
            status, _ = http("GET", o.get("url", ""), {"User-Agent": "linkedin-skill-desk"}, timeout=20)
        except TimeoutError:
            status = 0
        out.append({**o, "status": status, "ok": status == 200})
    return out


# ── writing: the checks every comment passes ─────────────────────────────────────────────────────────────────────────
def sentences(text: str) -> int:
    plain = re.sub(r"https?://\S+", "LINK", text or "")
    plain = re.sub(r"\b(e\.g|i\.e|vs|Mr|Ms|Dr|etc)\.", r"\1", plain)
    plain = re.sub(r"(\d)\.(\d)", r"\1\2", plain)
    return len([s for s in re.split(r"(?<=[.!?])\s+", plain.strip()) if s.strip()])


def problems(item: dict, cfg: dict) -> list:
    out, text = [], item.get("text") or ""
    links = re.findall(r"https?://\S+", text)
    bare = re.findall(r"(?<![/\w])(?:www\.)\S+\.\w{2,}\S*", re.sub(r"https?://\S+", "", text))
    if not text.strip():
        out.append("no text")
    if len(text) > MAX_CHARS:
        out.append(f"{len(text)} characters, over LinkedIn's {MAX_CHARS}")
    if item.get("kind", "comment") == "comment" and sentences(text) != 3:
        out.append(f"{sentences(text)} sentences, not three")
    if bare:
        out.append("a link without https://, so LinkedIn will not make it clickable")
    if len(links) > 1:
        out.append("more than one link")
    offer_urls = {o.get("url") for o in cfg.get("offers", [])}
    if links and not set(u.rstrip(".,)") for u in links) <= offer_urls:
        out.append("a link that is not one of their offers")
    if item.get("offer") and not links:
        out.append("marked as carrying the offer, with no link")
    if re.search(r"\bDM me\b|want the link\??", text, re.I):
        out.append("asks for a DM or a reply to get the link")
    if item.get("kind", "comment") == "comment" and item.get("urn") and not URN.match(item["urn"]):
        out.append("its URN is not urn:li:share:… or urn:li:ugcPost:…")
    return out


def _day(history: dict, d: str) -> dict:
    day = next((x for x in history.setdefault("days", []) if x.get("date") == d), None)
    if day is None:
        day = {"date": d, "items": []}
        history["days"].append(day)
    return day


def trim(history: dict) -> dict:
    history["days"] = sorted(history.get("days", []), key=lambda d: d["date"], reverse=True)[:DAYS_KEPT]
    return history


def add(history: dict, items: list, cfg: dict, d: str) -> dict:
    """Checks every item; adds them only if all pass, numbered after what the day already holds."""
    bad = {i: problems(it, cfg) for i, it in enumerate(items, 1)}
    bad = {i: p for i, p in bad.items() if p}
    comments = [it for it in items if it.get("kind", "comment") == "comment"]
    if sum(1 for it in comments if it.get("offer")) > MAX_OFFERS:
        bad[0] = [f"more than {MAX_OFFERS} comments carry the offer"]
    if bad:
        return {"added": 0, "problems": bad}
    day = _day(history, d)
    n = max([i["n"] for i in day["items"]] or [0])
    for it in items:
        n += 1
        kind = it.get("kind", "comment")
        day["items"].append({"n": n, "kind": kind, "who": it.get("who", ""), "headline": it.get("headline", ""),
                             "profile": it.get("profile", ""), "link": it.get("link", ""), "urn": it.get("urn", ""),
                             "text": it["text"], "their_words": it.get("their_words", ""),
                             "offer": bool(it.get("offer")), "why": it.get("why", ""),
                             "status": "waiting" if kind == "comment" else "to_paste", "at": ""})
    trim(history)
    return {"added": len(items), "problems": {}}


# ── the governor and the queue ───────────────────────────────────────────────────────────────────────────────────────
def cap(cfg: dict, today: date) -> int:
    g = cfg["governor"]
    since = g.get("last_warning") or g.get("first_day") or today.isoformat()
    weeks = (today - date.fromisoformat(since)).days // 7
    return CAPS[min(max(weeks, 0), len(CAPS) - 1)]


def posted_today(history: dict, d: str) -> int:
    day = next((x for x in history.get("days", []) if x.get("date") == d), {"items": []})
    return sum(1 for i in day["items"] if i.get("kind") == "comment" and i.get("status") == "posted")


def plan(history: dict, cfg: dict, at: datetime, hours: float, numbers: list | None = None) -> dict:
    """One comment now, then evenly over the window, ±2 minutes, never under 8 minutes apart; within the day's cap."""
    d = at.date().isoformat()
    day = _day(history, d)
    waiting = [i for i in day["items"] if i.get("kind") == "comment" and i.get("status") == "waiting"
               and (numbers is None or i["n"] in numbers)]
    room = cap(cfg, at.date()) - posted_today(history, d)
    held = waiting[max(room, 0):]
    waiting = waiting[:max(room, 0)]
    if not waiting:
        return {"items": [], "held": [i["n"] for i in held], "cap": cap(cfg, at.date())}
    gap = max(hours * 60 / len(waiting), MIN_GAP_MIN)
    t, out = at, []
    for k, it in enumerate(waiting):
        if k:
            t = t + timedelta(minutes=max(gap + random.uniform(-2, 2), MIN_GAP_MIN))
        out.append({"n": it["n"], "who": it["who"], "link": it["link"], "urn": it["urn"], "text": it["text"],
                    "profile": it.get("profile", ""), "at": t.isoformat(timespec="minutes"),
                    "idempotency_key": str(uuid.uuid4()), "status": "queued"})
    return {"date": d, "items": out, "held": [i["n"] for i in held], "cap": cap(cfg, at.date()), "paused": ""}


def stop_file(folder: Path) -> Path:
    return folder / "STOP"


def _comment(item: dict, cfg: dict) -> tuple[str, str]:
    """('posted', commentId) | ('stopped', why) | ('unknown', why): one try, and one retry with the same key."""
    k = key(cfg["zernio_key_env"])
    headers = {"Authorization": f"Bearer {k}", "Content-Type": "application/json",
               "Idempotency-Key": item["idempotency_key"]}
    url = f"{ZERNIO}/inbox/comments/{urllib.parse.quote(item['urn'], safe='')}"
    body = {"accountId": cfg["account_id"], "message": item["text"]}
    last = ""
    for _ in range(2):                 # Zernio replays the first answer for the same key, so a retry never posts twice
        try:
            status, text = http("POST", url, headers, body)
        except TimeoutError as e:
            last = f"no answer ({e})"
            continue
        if status >= 500:
            last = f"HTTP {status}"
            continue
        if WARN.search(text):
            return "stopped", f"HTTP {status}: {text[:300]}"
        if status not in (200, 201):
            return "stopped", f"HTTP {status}: {text[:300]}"
        try:
            cid = (json.loads(text).get("data") or {}).get("commentId") or ""
        except ValueError:
            cid = ""
        if not cid:
            return "unknown", f"HTTP {status} with no data.commentId: {text[:300]}"
        return "posted", cid
    return "unknown", f"{last}, twice: it may have posted. Check the post before trying it again"


def run(folder: Path, cfg: dict, history: dict, queue: dict, people: dict, dry: bool = False,
        sleep=time.sleep, clock=None) -> dict:
    """Posts each queued comment at its time; saves after every one, so a restart goes on and never reposts."""
    clock = clock or (lambda: now(cfg))
    if not dry and (not key(cfg["zernio_key_env"]) or not cfg.get("account_id")):
        return {"error": f"no Zernio key in ${cfg['zernio_key_env']} or no account_id in desk.json: run "
                         "`desk.py accounts`, or give the person the comments to paste"}
    for item in queue.get("items", []):
        if item["status"] in ("posted", "unknown", "stopped"):
            continue                   # a commentId or an unknown result is never posted again
        if queue.get("paused") or stop_file(folder).exists():
            queue["paused"] = queue.get("paused") or "they said stop"
            break
        when = datetime.fromisoformat(item["at"])
        if dry:
            item["planned"] = item["at"]
            continue
        while clock() < when:
            if stop_file(folder).exists():
                break
            sleep(min(30, max((when - clock()).total_seconds(), 0)))
        if stop_file(folder).exists():
            queue["paused"] = "they said stop"
            break
        status, what = _comment(item, cfg)
        item["status"], item["result"], item["posted_at"] = status, what, clock().isoformat(timespec="minutes")
        if status == "posted":
            _event(people, item, "commented", f"{what} on {item['link']}", "Zernio 200", item["posted_at"])
            _mark(history, queue["date"], item["n"], "posted", item["posted_at"], comment_id=what)
        else:
            queue["paused"] = what
            _mark(history, queue["date"], item["n"], "stopped" if status == "stopped" else "unknown",
                  item["posted_at"])
            if status == "stopped":
                cfg["governor"]["last_warning"] = clock().date().isoformat()
        save(folder / "queue.json", queue)
        save(folder / "history.json", trim(history))
        save(Path(cfg["people_file"]), people)
        save(folder / "desk.json", cfg)
        if status != "posted":
            break
    if not cfg["governor"].get("first_day") and not dry and any(i["status"] == "posted" for i in queue["items"]):
        cfg["governor"]["first_day"] = queue["date"]
        save(folder / "desk.json", cfg)
    return queue


def _mark(history: dict, d: str, n: int, status: str, at: str, comment_id: str = "") -> None:
    for it in _day(history, d)["items"]:
        if it["n"] == n:
            it["status"], it["at"] = status, at
            if comment_id:
                it["comment_id"] = comment_id


def _event(people: dict, item: dict, kind: str, ref: str, by: str, at: str) -> int:
    """One event per comment: written once, never again for the same ref."""
    prof = (item.get("profile") or "").rstrip("/")
    person = None
    if prof:
        person = next((p for p in people.setdefault("people", []) if any(
            i.get("kind") == "linkedin" and str(i.get("value", "")).rstrip("/").lower() == prof.lower()
            for i in p.get("ids", []))), None)
        if person is None:
            person = {"id": f"li-{vanity(prof)}", "name": item.get("who") or vanity(prof), "kind": "person",
                      "ids": [{"kind": "linkedin", "value": prof, "source": item.get("link", ""),
                               "checked": at[:10], "verified": True, "why": "the post's own author field"}],
                      "facts": {}, "events": []}
            people["people"].append(person)
    else:
        return 0
    if any(e.get("ref") == ref for e in person.setdefault("events", [])):
        return 0
    person["events"].append({"at": at, "kind": kind, "channel": "linkedin", "ref": ref, "confirmed_by": by})
    return 1


# ── by hand: "done 1-5" ──────────────────────────────────────────────────────────────────────────────────────────────
def numbers(said: str, count: int) -> list:
    s = said.lower().replace("done", "").strip()
    if s in ("", "all"):
        return list(range(1, count + 1))
    but = re.match(r"all but (.+)", s)
    if but:
        return [n for n in range(1, count + 1) if n not in numbers(but.group(1), count)]
    out = []
    for part in re.split(r"[,\s]+|\band\b", s):
        m = re.fullmatch(r"(\d+)\s*[-–]\s*(\d+)", part) or re.fullmatch(r"(\d+)", part)
        if m:
            a, b = int(m.group(1)), int(m.group(m.lastindex))
            out += [n for n in range(min(a, b), max(a, b) + 1) if 1 <= n <= count]
    return sorted(set(out))


def done(history: dict, people: dict, said: str, d: str, at: str) -> dict:
    """Replies to paste, and comments they posted themselves, marked from their own words."""
    day = _day(history, d)
    top = max([i["n"] for i in day["items"]] or [0])
    marked, events = [], 0
    for n in numbers(said, top):
        it = next((i for i in day["items"] if i["n"] == n), None)
        if not it or it["status"] not in ("waiting", "to_paste"):
            continue
        it["status"], it["at"] = ("pasted" if it["kind"] == "reply" else "posted"), at
        marked.append(n)
        kind = "replied" if it["kind"] == "reply" else "commented"
        events += _event(people, it, kind, f"{kind} by hand on {it['link']} ({d} #{n})",
                         "the person said posted", at)
    return {"marked": marked, "events": events}


# ── the report and the page ──────────────────────────────────────────────────────────────────────────────────────────
def _when(at: str) -> str:
    try:
        t = datetime.fromisoformat(at)
        return f"{t.hour % 12 or 12}:{t:%M} {'AM' if t.hour < 12 else 'PM'}"
    except (TypeError, ValueError):
        return ""


def _long(d: str) -> str:
    x = date.fromisoformat(d)
    return f"{x:%a} {x:%b} {x.day}, {x.year}"


def report(queue: dict) -> str:
    lines = []
    for it in queue.get("items", []):
        word = {"posted": f"posted {_when(it.get('posted_at', ''))}", "queued": "not posted",
                "unknown": "UNKNOWN: check the post before trying again", "stopped": "stopped"}[it["status"]]
        lines.append(f"{it['n']}. {it['who']}: {it['link']} ({word})")
    posted = sum(1 for it in queue.get("items", []) if it["status"] == "posted")
    lines.append(f"{posted} of {len(queue.get('items', []))} posted."
                 + (f" Stopped: {queue['paused']}. Nothing more posts until you say resume." if queue.get("paused")
                    else ""))
    return "\n".join(lines)


def page_doc(history: dict, queue: dict, today: date, zone_name: str) -> dict:
    d = today.isoformat()
    days = sorted(history.get("days", []), key=lambda x: x["date"], reverse=True)[:DAYS_KEPT]
    items = next((x for x in days if x["date"] == d), {"items": []})["items"]
    waiting = [i for i in items if i["kind"] == "comment" and i["status"] in ("waiting", "stopped", "unknown")]
    to_paste = [i for i in items if i["kind"] == "reply" and i["status"] == "to_paste"]
    done_ = sorted([i for i in items if i["status"] in ("posted", "pasted")], key=lambda i: i.get("at") or "",
                   reverse=True)

    def card(i, copy):
        meta = [i.get("why") or ""]
        if i["status"] in ("stopped", "unknown"):
            meta.append("stopped: not posted" if i["status"] == "stopped" else "unknown: check the post")
        return {"day": d, "n": i["n"], "title": i["who"], "tag": i.get("headline", ""), "meta": meta,
                "mark": "your offer" if i.get("offer") else "", "quote": i.get("their_words", ""),
                "text": i["text"], "copy": copy, "open": {"label": "Open post", "href": i["link"]}, "done": False}

    paused = queue.get("paused") if queue.get("date") == d else ""
    return {
        "title": TITLE,
        "date": f"{_long(d)} ({zone_name})",
        "counts": [[len(done_), "posted"], [len(waiting), "waiting"], [len(to_paste), "to paste"]],
        "banner": {"text": f"Stopped: {paused}. Nothing more posts until you say resume.", "tone": "stop"}
        if paused else None,
        "sections": [
            {"heading": "Waiting for your word", "items": [card(i, "Copy comment") for i in waiting],
             "note": f'Say "post the {len(waiting)} over the next two hours" in the chat, or change or drop any by number.',
             "empty": "Nothing waiting. Ask LinkedIn for today's comments."},
            {"heading": "Replies to paste", "items": [card(i, "Copy reply") for i in to_paste],
             "empty": "No replies to paste today."},
            {"heading": "Posted", "items": [{"row": True, "day": d, "title": i["who"], "href": i["link"],
                                             "right": f"{'Pasted' if i['status'] == 'pasted' else 'Posted'} "
                                                      f"{_when(i.get('at', ''))}".strip(), "done": True}
                                            for i in done_],
             "empty": 'None yet today. Say "done 1-5" in the chat for what you posted or pasted yourself.'},
        ],
        "past": {"heading": f"The last {DAYS_KEPT} days", "days": [
            {"day": x["date"],
             "label": f"{_long(x['date'])}: {sum(1 for i in x['items'] if i['status'] == 'posted')} posted, "
                      f"{sum(1 for i in x['items'] if i['kind'] == 'reply')} replies",
             "rows": [{"title": i["who"], "href": i["link"], "text": i["text"], "done": i["status"] in ("posted", "pasted"),
                       "status": {"posted": f"posted {_when(i.get('at', ''))}".strip(), "pasted": "pasted"}
                       .get(i["status"], "never posted")} for i in x["items"]]}
            for x in days if x["date"] != d]},
    }


# ── the command line ─────────────────────────────────────────────────────────────────────────────────────────────────
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dir", type=Path, default=Path("linkedin/desk"), help="the desk folder")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("fetch")
    p = sub.add_parser("pick")
    p.add_argument("candidates", type=Path, nargs="?")
    p.add_argument("--n", type=int, default=0)
    sub.add_parser("offers")
    a = sub.add_parser("add")
    a.add_argument("items", type=Path)
    q = sub.add_parser("queue")
    q.add_argument("--hours", type=float, default=0)
    q.add_argument("--only", default="", help='numbers, as they said them: "1-4, 7"')
    r = sub.add_parser("post")
    r.add_argument("--dry-run", action="store_true")
    sub.add_parser("stop")
    sub.add_parser("resume")
    sub.add_parser("report")
    dn = sub.add_parser("done")
    dn.add_argument("said")
    sub.add_parser("accounts")
    g = sub.add_parser("page")
    g.add_argument("--out", type=Path, default=Path("linkedin/LinkedIn Today.html"))
    for s in sub.choices.values():
        s.add_argument("--date", default="", help="YYYY-MM-DD in their time zone; today by default")
    args = ap.parse_args(argv)
    folder = args.dir
    cfg = settings(folder)
    at = now(cfg)
    if args.date:
        try:
            at = datetime.combine(date.fromisoformat(args.date), at.timetz())
        except ValueError:
            print(f"desk.py: --date {args.date!r} is not YYYY-MM-DD", file=sys.stderr)
            return 2
    d = at.date().isoformat()
    history = load(folder / "history.json", {"days": []})
    people = load(Path(cfg["people_file"]), {"version": 1, "people": [], "opt_outs": []})

    if args.cmd == "fetch":
        out = fetch(folder, cfg)
        print(json.dumps(out, ensure_ascii=False))
        return 3 if out.get("error") else 0
    if args.cmd == "pick":
        cands = load(args.candidates or folder / "candidates.json", [])
        out = pick(cands, people, cfg, history, at, args.n or cfg["round"]["count"])
        save(folder / "picked.json", out)
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return 0
    if args.cmd == "offers":
        out = offers(cfg)
        for o in out:
            print(f"{'ok ' if o['ok'] else 'LEFT OUT'} {o.get('name', '')}: {o.get('url', '')} (HTTP {o['status']})")
        return 0 if all(o["ok"] for o in out) else 1
    if args.cmd == "add":
        out = add(history, load(args.items, []), cfg, d)
        if out["problems"]:
            for i, ps in out["problems"].items():
                print(f"{'the batch' if i == 0 else f'item {i}'}: {'; '.join(ps)}")
            return 1
        save(folder / "history.json", history)
        print(f"{out['added']} added to {d} in {folder / 'history.json'}")
        return 0
    if args.cmd == "queue":
        only = numbers(args.only, 999) if args.only else None
        qd = plan(history, cfg, at, args.hours or cfg["round"]["hours"], only)
        save(folder / "queue.json", qd)
        for it in qd["items"]:
            print(f"{it['n']}. {it['who']} at {_when(it['at'])}")
        if qd["held"]:
            print(f"held back by today's cap of {qd['cap']}: {', '.join(map(str, qd['held']))}")
        if qd["items"]:
            ts = [datetime.fromisoformat(i["at"]) for i in qd["items"]]
            gaps = [round((b - a).total_seconds() / 60) for a, b in zip(ts, ts[1:])]
            print(f"{len(ts)} comment(s), the first at {_when(qd['items'][0]['at'])}, the last at "
                  f"{_when(qd['items'][-1]['at'])}" + (f", {min(gaps)} to {max(gaps)} minutes apart" if gaps else ""))
        return 0
    if args.cmd == "post":
        queue = load(folder / "queue.json", {"items": []})
        out = run(folder, cfg, history, queue, people, dry=args.dry_run)
        if out.get("error"):
            print(out["error"], file=sys.stderr)
            return 3
        if args.dry_run:
            for it in out["items"]:
                print(f"{it['n']}. {it['who']} at {_when(it['at'])} (dry run: nothing sent)")
            return 0
        print(report(out))
        return 0 if not out.get("paused") else 1
    if args.cmd == "stop":
        stop_file(folder).parent.mkdir(parents=True, exist_ok=True)
        stop_file(folder).write_text(at.isoformat(timespec="minutes") + "\n")
        print("stopped: nothing more posts until they say resume")
        return 0
    if args.cmd == "resume":
        stop_file(folder).unlink(missing_ok=True)
        queue = load(folder / "queue.json", {"items": []})
        queue["paused"] = ""
        save(folder / "queue.json", queue)
        print("resumed: run `desk.py post` to go on from the next comment")
        return 0
    if args.cmd == "report":
        print(report(load(folder / "queue.json", {"items": []})))
        return 0
    if args.cmd == "done":
        out = done(history, people, args.said, d, at.isoformat(timespec="minutes"))
        save(folder / "history.json", trim(history))
        save(Path(cfg["people_file"]), people)
        again = (at.date() + timedelta(days=AUTHOR_DAYS)).isoformat()
        print(f"marked: {', '.join(map(str, out['marked'])) or 'none new'}; {out['events']} new event(s) in "
              f"{cfg['people_file']}" + (f"; their authors are not picked again before {again}" if out["marked"] else ""))
        return 0
    if args.cmd == "accounts":
        k = key(cfg["zernio_key_env"])
        if not k:
            print(f"no Zernio key in ${cfg['zernio_key_env']}", file=sys.stderr)
            return 3
        status, text = http("GET", f"{ZERNIO}/accounts", {"Authorization": f"Bearer {k}"})
        if status != 200:
            print(f"Zernio answered HTTP {status}", file=sys.stderr)
            return 1
        data = json.loads(text)
        rows = data.get("accounts") or data.get("data") or (data if isinstance(data, list) else [])
        for acct in rows:
            if "linkedin" in json.dumps(acct).lower():
                print(f"{acct.get('_id') or acct.get('id')}: {acct.get('name') or acct.get('username', '')} "
                      f"({acct.get('platform', '')} {acct.get('type', '')})".strip())
        return 0
    if args.cmd == "page":
        queue = load(folder / "queue.json", {"items": []})
        html_ = today_page.render(page_doc(history, queue, at.date(), cfg.get("time_zone") or "UTC"))
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(html_, encoding="utf-8")
        print(f"{TITLE}: {args.out}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
