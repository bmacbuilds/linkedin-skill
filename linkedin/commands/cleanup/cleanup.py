#!/usr/bin/env python3
"""
cleanup.py - plain words and plain punctuation for a draft.

Two passes, in this order:

  1. TYPOGRAPHIC em dash -> comma, en dash -> hyphen, curly quotes -> straight,
                 ellipsis -> three dots, bullet -> hyphen.
  2. LEXICAL     replace the stock phrases in slop.json with plain words,
                 preserving capitalisation and leaving URLs untouched.

Sentence shapes (rule-of-three, "not just X, it's Y", hashtag walls) are
REPORTED, never auto-rewritten - rewriting a sentence's shape needs judgement,
so that is the model's job, not a regex's.

Usage
  python3 cleanup.py draft.txt
  python3 cleanup.py draft.txt --report
  pbpaste | python3 cleanup.py - --report
  python3 cleanup.py draft.txt --json
  python3 cleanup.py draft.txt -o clean.txt
"""

import argparse
import difflib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

URL_RE = re.compile(r"https?://\S+|www\.\S+|\S+@\S+\.\S+")
SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")


def load_lexicon(path=LEX):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def protect_urls(text):
    """Swap URLs for placeholders so no pass rewrites inside a link."""
    found = []

    def stash(m):
        found.append(m.group(0))
        return f"\x00URL{len(found) - 1}\x00"

    return URL_RE.sub(stash, text), found


def restore_urls(text, found):
    for i, url in enumerate(found):
        text = text.replace(f"\x00URL{i}\x00", url)
    return text


def pass_typographic(text, lex):
    hits = []
    for entry in lex["typographic"]:
        ch = entry["from"]
        n = text.count(ch)
        if not n:
            continue
        if ch in "—–":
            # A dash that ends a line is dropped, not made a comma: say so apart.
            ends = len(re.findall(r"[ \t]*%s[ \t]*(?=\n|$)" % ch, text))
            if ends:
                hits.append({"name": f"{ch} {entry['name']} at a line's end", "count": ends, "to": "(dropped)"})
            n -= ends
        if n:
            hits.append({"name": f"{ch} {entry['name']}", "count": n, "to": entry["to"].strip() or "(space)"})
        if ch == "—":
            # A dash that ends a line goes; " word — word " and "word—word" both collapse to a comma + space.
            text = re.sub(r"[ \t]*—[ \t]*(?=\n|$)", "", text)
            text = re.sub(r"\s*—\s*", ", ", text)
        elif ch == "–":
            text = re.sub(r"[ \t]*–[ \t]*(?=\n|$)", "", text)  # a dash that ends a line goes
            text = re.sub(r"\s*–\s*(?=\d)", "-", text)      # 5–10  -> 5-10
            text = re.sub(r"\s+–\s+", ", ", text)            # used as em dash
            text = text.replace("–", "-")
        else:
            text = text.replace(ch, entry["to"])
    # A comma inserted before existing punctuation reads wrong. A comma the writer put at the end of a line is
    # theirs, and stays.
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)
    return text, hits


def _match_case(src, repl):
    if not repl:
        return repl
    if src.isupper() and len(src) > 1:
        return repl.upper()
    if src[0].isupper():
        return repl[0].upper() + repl[1:]
    return repl


def pass_lexical(text, lex):
    """Replace slop words and phrases. Longest first so phrases win."""
    hits = []
    entries = sorted(lex["phrases"] + lex["words"],
                     key=lambda e: len(e["find"]), reverse=True)
    for entry in entries:
        find = entry["find"]
        pattern = re.compile(r"\b" + re.escape(find).replace(r"\ ", r"\s+") + r"\b",
                             re.IGNORECASE)
        found = pattern.findall(text)
        if not found:
            continue
        hits.append({"find": find, "replace": entry["replace"] or "(deleted)",
                     "count": len(found), "family": entry["family"]})
        text = pattern.sub(lambda m: _match_case(m.group(0), entry["replace"]), text)
    # Clean up after deletions. Deleting a whole clause leaves orphaned
    # punctuation behind ("system. ." or a line that now opens on a comma),
    # and that reads worse than the slop did.
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"(?m)^[ \t]*(?:[,.;:]+[ \t]*)+", "", text)
    text = re.sub(r"(?m)^[ \t](?=\S)", "", text)       # one space left by a deletion.
                                                      # Deeper indents are deliberate.
    text = re.sub(r"([.!?])[ \t]+[,;:]+[ \t]*", r"\1 ", text)  # the same after a full stop inside a line:
                                                      # "it. Let's face it, it works" lost its opener, not
                                                      # its sentence. Only a deletion leaves ". ,", so a
                                                      # writer's own "e.g.," stays.
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)      # an em dash became a comma,
                                                      # then the clause after it went
    text = text.replace("...", "\x00ELL\x00")          # protect real ellipses
    text = re.sub(r"\.\s*\.+", ".", text)
    text = re.sub(r"([!?])\s*\.", r"\1", text)
    text = re.sub(r"\.[ \t]*[!?]+", ".", text)          # "crucial. Follow for more!" lost its phrase, not its "!"
    text = text.replace("\x00ELL\x00", "...")
    text = re.sub(r"(?m)^[ \t]+$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # An em dash that became a comma, followed by a sentence connective, leaves
    # a splice ("is important, also, it's proof"). Promote it to a full stop.
    text = re.sub(r",\s*(also|so|still|basically|in the end)\s*,\s*",
                  lambda m: ". " + m.group(1)[0].upper() + m.group(1)[1:] + ", ", text)
    return text, hits


def scan_structures(text, lex):
    flags = []
    for s in lex["structures"]:
        try:
            pattern = re.compile(s["regex"], re.MULTILINE)
        except re.error:
            continue
        found = pattern.findall(text)
        if found:
            flags.append({"name": s["name"], "count": len(found), "fix": s["fix"]})
    # Sentence-length uniformity is structural too.
    lens = [len(s.split()) for s in SENT_RE.findall(text) if len(s.split()) > 2]
    if len(lens) >= 4:
        mean = sum(lens) / len(lens)
        var = sum((n - mean) ** 2 for n in lens) / len(lens)
        cv = (var ** 0.5) / mean if mean else 0
        if cv < 0.35:
            flags.append({
                "name": f"Uniform sentence length (variation {cv:.2f})",
                "count": len(lens),
                "fix": "Break one sentence in half. Let another run long. Machines write even.",
            })
    return flags


def restore_capitals(original, text):
    """Deleting an opener leaves the next word lower case.

    Only fix it for writers who capitalise their sentences in the first place:
    a deliberately lower-case voice is a style, not an artefact, and shouting
    over it would be exactly the kind of thing this script exists to stop.
    """
    starts = re.findall(r"(?:^|[.!?]\s+|\n)\s*([A-Za-z])", original)
    if not starts or sum(1 for c in starts if c.isupper()) * 2 < len(starts):
        return text
    # Inside a line, a sentence that starts after a full stop.
    text = re.sub(r"(?<=[.!?] )([a-z])", lambda m: m.group(1).upper(), text)
    # A line's first letter, only where the writer's own line started with a capital: a line can carry on the
    # sentence above it, and its lower case is the writer's. The passes keep the lines, so they pair one to one.
    before, after = original.split("\n"), text.split("\n")
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, before, after, autojunk=False).get_opcodes():
        if op == "replace" and i2 - i1 == j2 - j1:
            for i, j in zip(range(i1, i2), range(j1, j2)):
                was, now = LINE_START.match(before[i]), LINE_START.match(after[j])
                if was and now and was.group(2).isupper() and now.group(2).islower():
                    after[j] = now.group(1) + now.group(2).upper() + after[j][now.end():]
    return "\n".join(after)


LINE_START = re.compile(r"([^A-Za-z0-9]*)([A-Za-z])")


def clean(text, lex):
    raw_for_case = text
    text, urls = protect_urls(text)
    text, typo = pass_typographic(text, lex)
    text, lexi = pass_lexical(text, lex)
    text = restore_capitals(raw_for_case, text)
    text = restore_urls(text, urls)
    text = text.strip() + "\n"
    return text, {
        "typographic": typo,
        "lexical": lexi,
        "structures": scan_structures(text, lex),
        "lines": changed_lines(raw_for_case, text),
    }


def changed_lines(before, after):
    """Every line the cleanup changed, as [before, after]: the swaps above are counted by kind, and this shows each
    line they touched, with any punctuation or capital that changed around them, so nothing changes unreported."""
    a = [l.rstrip() for l in before.strip().splitlines()]
    b = [l.rstrip() for l in after.strip().splitlines()]
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal":
            out.append(["\n".join(a[i1:i2]), "\n".join(b[j1:j2])])
    return out


def render_report(report, out=sys.stderr):
    def head(title):
        print(f"\n{title}\n" + "-" * len(title), file=out)

    total = sum(h["count"] for h in report["typographic"]) \
        + sum(h["count"] for h in report["lexical"])

    lines = report.get("lines", [])
    head("CLEANUP REPORT")
    print(f"{total} changes made, on {len(lines)} line{'' if len(lines) == 1 else 's'}, "
          f"{len(report['structures'])} sentence shapes flagged for rewrite", file=out)

    if report["typographic"]:
        head("1. PUNCTUATION")
        for h in report["typographic"]:
            print(f"  {h['count']:>3}x  {h['name']}  -> {h['to']}", file=out)
    if report["lexical"]:
        head("2. STOCK PHRASES")
        for h in report["lexical"]:
            print(f"  {h['count']:>3}x  {h['find']}  -> {h['replace']}   [{h['family']}]", file=out)
    if lines:
        head("EACH LINE THAT CHANGED")
        for before, after in lines:
            print(f"  - {before}\n  + {after}", file=out)
    if report["structures"]:
        head("3. SENTENCE SHAPES  (not changed - rewrite these yourself)")
        for h in report["structures"]:
            print(f"  {h['count']:>3}x  {h['name']}\n        {h['fix']}", file=out)
    if not any(report.values()):
        head("CLEAN")
        print("  Nothing to change.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Plain words and plain punctuation for a draft.")
    ap.add_argument("input", nargs="?", default="-", help="file, or - for stdin")
    ap.add_argument("-o", "--out", help="write cleaned text here instead of stdout")
    ap.add_argument("--report", action="store_true", help="print what changed, to stderr")
    ap.add_argument("--json", action="store_true", help="emit {text, report} as JSON")
    ap.add_argument("--lexicon", default=LEX, help="path to slop.json")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    lex = load_lexicon(args.lexicon)
    cleaned, report = clean(raw, lex)

    if args.json:
        print(json.dumps({"text": cleaned, "report": report}, indent=2, ensure_ascii=False))
        return
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(cleaned)
        print(f"wrote {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(cleaned)
    if args.report:
        render_report(report)


if __name__ == "__main__":
    main()
