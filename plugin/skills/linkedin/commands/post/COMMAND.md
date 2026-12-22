---
title: write a post
ask: Write a LinkedIn post from my idea
description: >-
  Write a LinkedIn post from a raw idea using 21 proven hook formulas, in the user's own voice, cleaned up so it
  reads as them. Use whenever the user wants a LinkedIn post, a hook, a draft for the feed, "post about X", "turn
  this into a LinkedIn post", or asks for hook options. Produces three hook options, one full draft, and a copy-ready
  block that is never published without an explicit yes.
---

# Write a post

Turns one raw idea into a LinkedIn post that sounds like the person who
posted it.

**The post is theirs.** It holds what they told you, in their words, and three
things from you: the hook, joining lines that state no fact, and the closing
question. Never a lesson, advice to the reader, why their kind of work matters,
or what the money or the time could have gone to ("that's money that could
have gone to payroll", "this is why it matters"). A point is theirs to make:
ask for it (step 4), never write it, even marked as yours.

**Story first, then one draft.** A short idea with no ending is not a post yet:
a draft of it only hands their own message back in shorter lines. Its first
reply is two or three hooks and one question, "What happened next?", and no
draft (step 1). The draft comes when the story is in.

**Every message that shows a draft has the same parts, in this order:** the post
in a block to copy, one line under it (the hook's name, the length, and which
lines are your wording, named by their place and never quoted), and one ask.
Each line of the post appears once in the message, in that block.

## Before you write

1. Read `~/.claude/linkedin/voice.md` if it exists, or the notes block they
   pasted. That is the user's voice profile: how they talk, what they never
   say, who they are talking to. With neither, do not invent a voice and do
   not hold the post for one: take the voice from how they write to you here,
   their own words for things, and their own sentences where they fit ("nobody
   warned me"). Their past posts are an extra, so they wait for the message
   that logs their first post (step 5): "I wrote this from how you write here.
   Paste three of your past posts any time and I'll match them." Leave that
   line out for a person who told you they have never posted. When they paste
   posts, infer the voice from those and write the file. Never say a draft is
   "only your words".
2. Read `hooks.json` in this folder. All 21 formulas, with templates, filled
   examples, what each is for, and how each one usually gets ruined.
3. Sort the idea before you draft anything. Never pad it.
   - **A topic, with nothing that happened** ("post about AI"): no hooks yet.
     Ask for the one specific true thing: "What happened that made you want to
     post about this?"
   - **Something that happened, with no ending yet,** or any idea that would
     make a post under about 400 characters: the hooks and "What happened
     next?", and no draft (step 1 of the loop).
   - **A whole story** (what happened and how it ended): the hooks and the
     draft in one message.

   One question asks for one thing: "What did it cost you before?", and only
   after their answer, "Who was it for?" Two asks joined by "and" are two
   questions. A post needs one specific true thing. Get it before writing.

<!-- formulas:start (the names in post/hooks.json; tests/test_tools.py checks they match) -->
**The 21 hook formulas, for a chat where `hooks.json` cannot be read:** #1 Contrarian Take, #2 Number Reveal, #3 Mistake Confession, #4 Before / After, #5 The List Promise, #6 Insider Secret, #7 The Callout, #8 Question Trap, #9 Story Cold Open, #10 The Receipt, #11 Myth Bust, #12 The Comparison, #13 Permission Slip, #14 Pattern Interrupt, #15 The Warning, #16 Good vs Great, #17 Time Anchor, #18 The Unpopular Rule, #19 Curiosity Gap, #20 The Walk-Away, #21 The Direct Value. With no file, name a formula only by one of these, and say under the three hooks, in one line, that `hooks.json` was not read here, so no formula's template or example was.
<!-- formulas:end -->

## The shape

LinkedIn rewards dwell time, saves and comments, in that order. So:

```
Line 1     the hook. Alone. It has to survive truncation at ~140 chars mobile.
Line 2     the payoff of line 1, not setup for line 3.
Body       short paragraphs, 1-3 lines each, blank line between every one.
           No wall. The white space is the format. Sentences that belong
           together share a paragraph: one sentence a line, all the way
           down, reads choppy.
The turn   their own point, in their own words. Never a line you write to reframe it.
Close      one specific question, or one instruction. Never both.
```

Length: a post is as long as what they told you, and no longer. A full story
lands at 900-1,300 characters. Over 2,000 needs to earn every line, and the
"see more" tap has to be paid for by line 2. Under 400, a part of the story is
missing and only they have it: ask for it (steps 1 and 4), never fill it.

Never add a line, a scene or a detail of what happened to reach a length, and never guess a length: the only
length you state is one you counted. Where no code runs, count each line and add them up before you write the
number, then show the total alone: "412 characters". Never the sum, and never "counted by hand". Show the lines'
counts only when they ask how you counted.

## The loop

**1. Pick three hooks, not one.** Run the idea through `hooks.json` and choose
the three formulas that genuinely fit it, and fit what they told you: where a
formula needs a claim about others ("most people in my field...") or a number they did
not give, pick another formula. Different formulas, not three
variations of one; two when only two fit. Show them once, as numbered lines,
and say which you would ship and why, in one sentence.

**For an idea with no ending yet, that is the whole first reply:** the hooks,
your pick, and **What happened next?** No draft and nothing under it. They may
answer with the story, pick a hook, or both. If they say that is all of it, or
"just write it", write the post from what there is, with no word on its
length, and never ask the same question twice.

**2. Draft the full post** on the strongest hook. Their claim goes in word for word: they said "nobody wants the
meetings back", so the post says "nobody wants the meetings back", never "nobody has asked for them back". A rewording
that says more than they did, or something else, is a claim they did not make. Your own lines only join their facts:
a hook made from their words, a line that states no fact ("Here's what changed."), and the closing question. A line of
yours never says what happened, who does what, what people think, what it replaced or what it all means ("everyone
writes it", "that's the whole replacement", "the meeting was never the point"): that is a claim they did not make, so it
is a `{{blank}}` or it is left out. When the story came after the hooks, draft on the hook they picked, or on your
pick; where what they added makes a stronger first line, use that and name its formula.

**3. Clean it up.** Run the draft through `/linkedin-cleanup` before showing it. Every
post from this skill ships cleaned up. That is not an optional extra step, it
is the reason the draft is worth reading. The post they see is the cleaned
one, and the message says nothing about the cleanup. Say nothing about tools,
approvals or checks that did not run: do the check by hand (straight quotes
and apostrophes, no em dash, no stock phrase, none of the cleanup's sentence
shapes).

**4. Show the draft, once.** Before you show it, read each line against what they
told you. Every line is their words, worked out from them, a `{{blank}}`, or one
of your joining lines; anything else comes out. The message that shows a draft
holds only these, in this order:

1. The hooks and your pick, only when this is your first reply.
2. The post, copy-ready, in a fenced block, exactly as it should be pasted. No
   line of it is written a second time anywhere in the message.
3. One line: the hook's name, the length, and your wording, named by its place
   and never quoted. Add `post at:` only from their plan.
4. The files line, only when you saved a file for them (in the main page's
   words; a working file you made to run a tool is never named, and a file you
   name comes with its text shown here to copy).
5. The one ask.

```
#17 Time Anchor · 1,140 characters · my wording: the hook and the closing question

Reply "yes" to log it, or tell me what to change.
```

Nothing else: no `POST READY` block, no `cleanup:` line, no list of quoted
lines, no word on the voice, never "everything else is yours", "the rest is
your facts", "your facts in your words" or "I added nothing", never a note on
why it is short, never a figure or past posts that would help, never how long
it will be once a blank is filled.

**The one ask** is that log line, unless one of these comes first:

- A `{{blank}}` to fill: ask for that alone, and offer the log once it is answered.
- The draft has no point of theirs yet: **What would you tell someone in the
  same spot?** Or say "yes" to keep it as it is. Their point, in their words,
  becomes the turn.
- It is still under 400 characters after that: **Who do you most want to read
  this?** Or say "yes" to keep it as it is. Their reader shapes the closing question.

Ask each once, and never one they have already answered. Their answer goes into the next draft in their own
words. Each answer is also a note about them, and so is the result they gave to "What happened next?": keep it
in `voice.md` (the result under "Proof I can use", their point under "My positions", their reader under
"Who I am writing for"), so the next post, their profile and their comments use it without asking again.

**5. Never publish.** This skill produces text. The user posts it. On "yes",
append the post to `~/.claude/linkedin/log.md` with the date, the hook used
and the first line, so `/linkedin-audit` has a history to work from later.
Where you cannot keep a file, give their notes block (the rule "One notes
block": it is shared with the comment desk) with this post under "Posted",
and say only "Save this block: it is your log line and your notes."
Never a word about a file you could not write. After their first post, when
you had no past posts of theirs, add the one line on the voice ("Before you
write", step 1). End that message on one next step, as its one
question: "What next? 1. Build relationships through comments (my daily comment
desk). 2. Another post from this same story. 3. Plan my week on LinkedIn."

## Rules that make the difference

- **One idea per post.** If the draft has two, you have two posts. Say so.
- **Numbers over adjectives.** "$4,200" beats "a lot". If the user has not
  given you a number, ask for one rather than writing around the hole.
- **No engagement bait.** "Thoughts?" and "Agree?" are dead. The closing
  question has to be one only this post could ask.
- **Three hashtags maximum**, at the bottom, and only if they are real
  categories someone follows.
- **No links in the post body.** LinkedIn suppresses posts with outbound
  links. Put the link in the first comment and say so in the line under the post.
- **Never fabricate.** No invented metrics, clients, revenue figures or
  outcomes under the user's name, even as a placeholder. If a number is
  needed and unknown, leave `{{your number}}` in the draft and flag it.

## Example

This shows the shape of the output, not real results: its second and third hooks
use numbers nobody gave. Use only the person's own facts in a hook.

```
/linkedin-post we built an internal tool that cut proposal time from 5 hours to 20 min
```

```
HOOKS
1. #17 Time Anchor    Writing a proposal used to take me 5 hours. It now takes 20 minutes.
2. #12 Comparison     A $12,000 proposal writer vs a weekend and a template. The weekend won.
3. #3  Mistake        For two years I charged clients for hours I was wasting on formatting.

Shipping #17: the ratio is believable and the number is yours.
```
