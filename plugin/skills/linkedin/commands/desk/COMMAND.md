---
title: run my daily comment desk
ask: Build relationships through comments (my daily comment desk)
description: >-
  The daily comment desk: ten posts a day from people in their space, a three-sentence comment written in full for
  each, posted over two hours through their own Zernio account on their word (or pasted by them), replies to paste
  under people who commented, and the LinkedIn Today page. Use when the user says "comment desk", "today's LinkedIn
  comments", "post the 10", "done 1-5", "stop the desk", "resume" or "LinkedIn Today".
---

# The comment desk

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/linkedin-skill

Relationships on LinkedIn are built in the comments now: a real comment on the right person's post, early, every
day. The desk does that round with them. Each day: ten posts from people in their space, a comment written in full
for each, posted on their word, every link back to them, and a few replies they paste by hand. One page, LinkedIn
Today, holds the day and the last 8 days.

The helper is `desk.py`, beside this file, Python 3 with nothing installed. Its files live in `linkedin/desk/`.
Where code cannot run, do the same steps by hand: the list in the chat, and they post.
Say nothing about tools, approvals or checks that did not run: do the step by hand and say what was done, never
how, and never why a command did not run.

**No post read, no comment written.** Every comment is written from a post whose words are in this conversation:
pasted, in a screenshot, or fetched by `desk.py`. With no post yet there are no comments yet: say so in one line and
give today's searches (step 2 below). Never comments "for when someone posts about X", by type of post or as
samples, and never a post, a person or a post link you made up.

## Their first day: they bring the posts

The desk needs no account and no key, and a first day never asks for one. Three messages to their first comments:

1. **Ask one thing, their topics,** after one line on how the desk works: "You show me posts from people in your
   space (a screenshot of your LinkedIn feed is enough), I write a three-sentence comment for each, and you paste
   them." That line and the question are the whole message: no list of what the desk will do. Before their first
   comments, never ask for their profile link, an offer, a time zone, Zernio or a key; keep what they volunteer. Where files can be kept, their topics go in `linkedin/desk/desk.json` (`topics`), named
   only when the round is done; on a later day, start at step 2. If their message already holds posts or a
   screenshot, go to step 3.
2. **Give today's searches, ready to tap:** one line for each topic, five at most. Each is a LinkedIn search for
   posts from the last 24 hours, newest first, built from their own topic words (a space becomes `%20`; change
   nothing else). It is a search, not a post you found, so it needs no web search:
   `https://www.linkedin.com/search/results/content/?keywords=B2B%20sales&datePosted=%22past-24h%22&sortBy=%22date_posted%22`
   **When they named a place** ("around Austin"), the first two searches are a topic with their place after it
   (`keywords=B2B%20sales%20Austin`), and one line says so: "The first two find only posts that name Austin, so
   they can be empty. The others are wider." Keep the place with their topics.
   Add one line on whose posts to pick: people they want to know (buyers, peers, people who send them work), not
   others selling what they sell, and: "If you see older posts, set Date posted to Past 24 hours." Its one ask: "Send
   me a screenshot of what you see, or paste up to ten posts: the person's name and the post's words. Your own feed
   works too." Never search the web for posts first: a web search cannot read LinkedIn posts, and the wait gives
   them nothing.
3. **Write a comment for every post you can read,** as step 4 of "Message 1" below says, in one numbered list: the
   person, the post's link if they gave it, and the comment in full. A post cut off in a screenshot gets a comment
   only from the words you can read, or is skipped in one line. Fewer than ten is still a round. Then the line on
   whose wording it is, and the one ask: *Paste each under its post, then say "done 1-3", or change any by number.*
   The list, the wording line and the one ask are the whole message.
4. **After their first round (their "done"), ask once for their own proof,** when their notes hold none. It is
   that message's one ask: "One question, so your next comments can speak from your own work: **what is one thing
   you have seen or fixed on a job lately?**" Keep the answer in their notes under "Proof I can use", in their
   words, show the notes block with it in, and use it from then on (step 4 of "Message 1").
5. **Your reply to their answer ends, once, on one line:** "The desk can also find the posts itself each morning,
   and post the comments you approve for you. Each takes an account of your own: say "set up the full desk"." Only
   then the set-up below.

**When they ask what Zernio is:** a separate service that posts the comments they approve to LinkedIn for them,
through LinkedIn's official API, with an account they make. They do not need it: they can paste.

## The full desk: set it up, once

Only when they ask for it, or say they have a key. Ask one thing per message, and write each answer into
`linkedin/desk/desk.json` without naming the file each time;
name the folder once, when set-up is done, with the main page's sentence for where files are, word for word:

1. **Their space:** the topics they comment on (`topics`), a few words each.
2. **Their own LinkedIn profile link** (`me`), so their own posts are never picked.
3. **Their offer, if they have one** (`offers`): a name, the link, one line on what it gives, and when it fits. Or
   none. Use their words for what it is, never a word you chose.
4. **Their time zone** (`time_zone`, such as `America/Los_Angeles`).
5. **Posting for them, if they want it.** They make a Zernio account and an API key themselves, and set the key as
   an environment variable on the computer where the desk runs (`ZERNIO_API_KEY`, or the name they choose in
   `zernio_key_env`). Never ask for the key in the chat and never type it. Then run `desk.py accounts`, and save the
   LinkedIn personal account's id as `account_id`; ask only if there are two. Without Zernio, the desk writes and
   they post.
6. **Finding posts on its own, if they want it:** a ScrapeCreators key, the same way (`SCRAPECREATORS_API_KEY`).
   Without one, they bring the posts, as on their first day.
7. **The page, where your app can publish one:** "Want LinkedIn Today as a private page you can open on your phone,
   updated each time?" Save their answer as `publish_page` (true or false). Never publish it without that yes.

Their people file is `linkedin/people.json` (`people_file`); if they use Launcher too, point both at one file.

## Message 1: today's ten

1. `python3 desk.py offers`, always, first, even when they gave the link a minute ago: each offer's link must open
   before it goes in a comment. One that does not is left out today, and the message says so in one plain sentence,
   with no question about it: that message's one ask stays the posts (or message 1's own).
2. **Find the posts.** With a ScrapeCreators key, `python3 desk.py fetch` (it prints the credits left). Without one,
   the posts are the ones they bring ("Their first day", steps 2 and 3): write them to
   `linkedin/desk/candidates.json`: `[{link, urn, who, headline, profile, text, comments, published, source}]`, with
   `source` "pasted", `published` the time the post shows, or now when it shows none, and `profile` from the post's
   link when it has one (`linkedin.com/posts/<name>_…` gives `https://www.linkedin.com/in/<name>`), so the people
   file can keep them. A post whose text you cannot read is skipped, never guessed.
3. `python3 desk.py pick`: posts about their topics first, people from their pool next, newest first; never their own
   posts, anyone opted out, an author commented on in the last 7 days, the same post twice, posts over 48 hours old,
   posts with more than 500 comments, job posts, grief, health, politics, giveaways or "comment X to get Y" bait.
   It says why it skipped each one.
4. **Write each comment.** Exactly three sentences. It names a number, a claim or a thing from that post, and says
   something none of the comments already there says. Pick its shape from `/linkedin-comment`'s nine types, and
   keep that command's Never list. No "Great post", no hashtags, no emoji unless they write with them. Never say they
   used a product, did something or said something they did not. A question is about the work in the post, never
   about a job, an opening or an offer it mentions: that reads as asking for one. **Their own proof,** from their
   notes or from what they told you here, wherever a post is about something they have done or seen: one of the
   three sentences says it in their words ("We tried that on 3 hires last year, and 2 were our best"), as the
   receipt or the datum, never as a pitch (no price, no "I can do yours"), and each story at most once in a
   round. With no proof of theirs that fits, the comment speaks only about the post. Under 1,250 characters.
   **The offer,** at most 3
   of the 10, only where the post itself shows interest in what the offer does: the third sentence, helpful, one
   clause, its link in full with `https://`. Never "DM me", never "want the link?", never a second link.
5. `python3 desk.py add linkedin/desk/today.json` with the ten as `[{kind: "comment", who, headline, profile, link,
   urn, text, offer, why}]`. It refuses the batch if any comment breaks a rule above, and says which: fix those and
   run it again. Never show a comment it refused.
6. With Zernio set up, `python3 desk.py queue --hours 2`: the times if they post now, and how far apart, as it
   prints them. Never work out a time or a gap yourself.

Then message 1: one numbered list, nothing for them to fill in. Each item: the person and their headline, one line
on why they were picked (from `pick`), the post link, the comment in full, "carries your offer" where it does, and,
with Zernio, its time from `queue`. Under the list, one line: every sentence of these comments is your wording,
written from each post, and none says anything about them they did not tell you. Its last line, and its only ask,
with Zernio: *Say "post the 10 over the next two hours", or change or drop any by number.* Without it: *Paste each
under its post, then say "done 1-10", or change or drop any by number.* "change 3: …", "drop 5" and "swap 7" each
show only that item again.

## Posting, on their word

Nothing posts until they say so for today's batch, in words like "post the 10 over the next two hours".

- `python3 desk.py queue --hours <their window>` (add `--only "1-4, 7"` for some), then `python3 desk.py post` in the
  background (in Claude Code, a background task; for a long window, one that outlives the chat, such as `nohup`).
  It posts one comment about every 12 minutes, never closer than 8, through their Zernio account.
- **It stops the whole queue** at the first warning, any 4xx or 429, or an answer that mentions a restriction or
  spam, and the daily cap goes back to 10 (10 a day in week 1, 15 in week 2, 20 from week 3). Say the exact message
  it printed, and that nothing more posts until they say "resume".
- **A timeout is unknown,** never "failed": it may have posted. It is never posted again until the post is checked.
- "stop the desk": `python3 desk.py stop`. "resume": `python3 desk.py resume`, then `python3 desk.py post`.
- Never say a comment posted unless `post` or `report` printed it.

**The report.** When the round ends or stops, `python3 desk.py report`, shown as it printed: each person, the post
link and the time it posted, then the totals and any stop. They open each link to react and add more.

## Message 2: replies to paste

Up to 5 replies under people who commented on today's posts and talk about their topics or a problem their offer
solves (the `their_comments` of a post you read). Each: who they are, their words quoted, the post link, and the
reply in full, with the offer where it fits. Add them with `desk.py add` as `{kind: "reply", …, their_words}`; they
are numbered after the comments. The steps for them: open the post, find the comment, tap Reply, paste. Its only
ask: *Say "done 11-15", or which ones you pasted.*

## "done"

On "done 11-15", "done all but 4", or "done 1-10" for comments they posted themselves: pass their words exactly to
`python3 desk.py done "<their words>"`, and say what it printed, in its own numbers and dates. Never mark anything
they did not name, and never add a number or a date it did not print. Where code cannot run, say which numbers you
marked, in one line with no word on how, and give their notes block to save (the rule "One notes block": it is shared with their posts), with
their topics and place and, under "Commented on", today's date and each person with the post's link. Ask for it
back tomorrow: nobody gets a second comment within 7 days.

## The LinkedIn Today page

`python3 desk.py page` builds `linkedin/LinkedIn Today.html` from the desk's history, the same every time: today's
comments waiting for their word, replies to paste, what posted (newest first), and the last 8 days below. Each item
has Copy and Open post side by side, and a check box they tap for their own mark. Build it again after message 1,
after the round, and after "done". The first time you name a file you made (the page, the people file, the
history), and when the day's round is done, use the main page's sentence for where it is, word for word, with how
to keep it. In between, its name is enough.

| Where they are | The page |
|---|---|
| An app that can publish a page and update it by its link (Claude Code with artifacts, for one) | Only if `publish_page` is true (their yes at set-up): publish it, private, with the title "LinkedIn Today", and keep its link in `desk.json` as `today_page_url`. Every later build publishes to that same link. Without that yes, the file. |
| An app that can run code but not publish pages | The file, with where it is, in the main page's words. |
| A chat with no code | Today's list in the chat as the page would show it. Give the history as a block to save, and ask for it back tomorrow. |

**Every morning, on its own.** Where their app runs scheduled tasks, offer once to set one up: a daily task that
asks for "today's LinkedIn comments". Set it up only on their yes. Posting still waits for their word each day.

## Never

- Never post without their word for that day's batch, and never more than the day's cap.
- Never use a browser tool or their login to post or read LinkedIn, and never scrape it with a script of your own:
  LinkedIn's official API through their own Zernio account, or they post.
- Never type, print or save a key, and never ask for one in the chat.
- Never send a connection request or a DM from the desk.
- Never post an item again whose result is unknown, before the post is checked.
- Never ask anyone for a like, a follow or a reply in a comment.
