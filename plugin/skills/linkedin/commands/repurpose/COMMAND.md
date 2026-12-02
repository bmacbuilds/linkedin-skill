---
title: turn one long piece into a week of posts
ask: Turn my video or newsletter into a week of posts
description: >-
  Turn one long asset - a YouTube video, podcast, newsletter, blog post, transcript or client call - into a week of
  LinkedIn posts. Use when the user says "repurpose this", "turn this into posts", "I have a video/newsletter/
  transcript", or pastes a long piece of content and wants it on LinkedIn.
---

# Turn one long piece into a week of posts

One good long asset contains four to six posts. Most people extract one and
throw the rest away.

## Input

A transcript, an article, a newsletter, a script, a call summary. If the user
gives a YouTube URL and there is a transcript tool available in the session,
use it; otherwise ask them to paste the text. Read the whole thing before
extracting anything.

## Extract, do not summarise

A summary of a video is not a post. Nobody wants the summary. Go through the
asset and pull out the things that stand alone:

| pull | what it is |
| --- | --- |
| **Claims** | every sentence that would start an argument |
| **Numbers** | every figure, cost, duration, percentage |
| **Stories** | every moment with a person, a scene and a cost |
| **Mechanisms** | every "the way this works is..." explanation |
| **Mistakes** | every admission of something that went wrong |
| **Lines** | every sentence that is already quotable as-is |

List what you found, with counts, before writing anything. If the asset yields
fewer than four items, it is thin, and four posts squeezed out of it will be
thin too. Say that.

## Then build the week

Each extract becomes one post, and each post has to stand completely on its
own - the reader has not seen the video and never will. Never write "as I
mentioned in my latest video". The post is the thing.

Assign a hook formula from `../post/hooks.json` to each, and vary them: five
posts from one source with the same hook shape reads as a content mill.

Order them across the week so the strongest claim goes first, the story goes
midweek, and the mechanism post goes last, when people who liked the earlier
ones are watching for it.

<!-- formulas:start (the names in post/hooks.json; tests/test_tools.py checks they match) -->
**The 21 hook formulas, for a chat where `hooks.json` cannot be read:** #1 Contrarian Take, #2 Number Reveal, #3 Mistake Confession, #4 Before / After, #5 The List Promise, #6 Insider Secret, #7 The Callout, #8 Question Trap, #9 Story Cold Open, #10 The Receipt, #11 Myth Bust, #12 The Comparison, #13 Permission Slip, #14 Pattern Interrupt, #15 The Warning, #16 Good vs Great, #17 Time Anchor, #18 The Unpopular Rule, #19 Curiosity Gap, #20 The Walk-Away, #21 The Direct Value. With no file, name a formula only by one of these, and say its template and example were not read.
<!-- formulas:end -->

## Output

```
SOURCE: "Why we killed discovery calls" (18 min, 3,400 words)

FOUND  4 claims, 6 numbers, 2 stories, 3 mechanisms, 1 mistake, 5 quotable lines

WEEK
TUE  #1  Contrarian    Discovery calls are a tax you pay for a bad website
WED  #17 Time Anchor   We got 6 hours a week back by deleting one calendar link
THU  #9  Cold Open     "Can we just hop on a quick call?"
FRI  #21 Direct Value  The 4-question form that replaced the call. Steal it.

Say "write Tuesday" and I will draft it.
```

Then draft on request, one at a time, each through `/linkedin-post` and `/linkedin-cleanup`.
Do not dump four finished posts at once - they will all sound the same, and
the user will edit none of them.
