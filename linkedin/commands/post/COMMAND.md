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

**Every message that shows a draft has the same parts, in this order:** three
hooks (first draft only), the post in a block to copy, the `POST READY` block
(`hook:`, `length:` in characters as you counted them, `cleanup:`), `My wording:`
with each line of yours quoted, and one ask. Under 400 characters, that ask is
"What happened next?".

## Before you write

1. Read `~/.claude/linkedin/voice.md` if it exists. That file is the user's
   voice profile: how they talk, what they never say, who they are talking to.
   If it does not exist, ask for **three of their own past posts**, infer the
   voice from those, and write the file. Do not skip this and do not invent a
   voice. A post in the wrong voice is worse than no post. In a chat where no file
   can be read, the voice file cannot be read either: ask for the posts all the same.
   That ask is a message's one question, and the first one: never skip it, and never
   tuck it under another question ("send them later"). It is the whole message,
   with no word on what you looked for or on the post to come: "Can you paste
   three of your own past LinkedIn posts, so this sounds like you? If you have
   never posted, say "none" and I'll write it now." If they have none, write the
   draft now and take the voice from how they write to you here: their own words
   for things, and their own sentences where they fit ("nobody warned me"). Say in
   one line that the voice came from their messages here, not from past posts
   (never that the draft is "only your words").
2. Read `hooks.json` in this folder. All 21 formulas, with templates, filled
   examples, what each is for, and how each one usually gets ruined.
3. If the idea is thin - "post about AI" - do not pad it. Ask for what is
   missing one question at a time, the one that matters most first: what
   happened, to whom, or what it cost or returned. One question asks for one
   thing: "What did it cost you before?", and only after their answer, "Who was
   it for?" Two asks joined by "and" are two questions. A post needs one
   specific true thing. Get it before writing.

<!-- formulas:start (the names in post/hooks.json; tests/test_tools.py checks they match) -->
**The 21 hook formulas, for a chat where `hooks.json` cannot be read:** #1 Contrarian Take, #2 Number Reveal, #3 Mistake Confession, #4 Before / After, #5 The List Promise, #6 Insider Secret, #7 The Callout, #8 Question Trap, #9 Story Cold Open, #10 The Receipt, #11 Myth Bust, #12 The Comparison, #13 Permission Slip, #14 Pattern Interrupt, #15 The Warning, #16 Good vs Great, #17 Time Anchor, #18 The Unpopular Rule, #19 Curiosity Gap, #20 The Walk-Away, #21 The Direct Value. With no file, name a formula only by one of these, and say under the three hooks, in one line, that `hooks.json` was not read here, so no formula's template or example was.
<!-- formulas:end -->

## The shape

LinkedIn rewards dwell time, saves and comments, in that order. So:

```
Line 1     the hook. Alone. It has to survive truncation at ~140 chars mobile.
Line 2     the payoff of line 1, not setup for line 3.
Body       short paragraphs, 1-3 lines each, blank line between every one.
           No wall. The white space is the format.
The turn   their own point, in their own words. Never a line you write to reframe it.
Close      one specific question, or one instruction. Never both.
```

Length: a post is as long as what they told you, and no longer. A full story
lands at 900-1,300 characters. Over 2,000 needs to earn every line, and the
"see more" tap has to be paid for by line 2. Under 400, a part of the story is
missing and only they have it: ask for it (step 4), never fill it.

Never add a line, a scene or a detail of what happened to reach a length, and never guess a length: the only
length you state is one you counted. Where no code runs, the `length:` line shows each line's count and their
sum, "counted by hand".

## The loop

**1. Pick three hooks, not one.** Run the idea through `hooks.json` and choose
the three formulas that genuinely fit it, and fit what they told you: where a
formula needs a claim about others ("most people in my field...") or a number they did
not give, pick another formula. Different formulas, not three
variations of one. Show them as three numbered lines and say which you would
ship and why, in one sentence.

**2. Draft the full post** on the strongest hook. Their claim goes in word for word: they said "nobody wants the
meetings back", so the post says "nobody wants the meetings back", never "nobody has asked for them back". A rewording
that says more than they did, or something else, is a claim they did not make. Your own lines only join their facts:
a hook made from their words, a line that states no fact ("Here's what changed."), and the closing question. A line of
yours never says what happened, who does what, what people think, what it replaced or what it all means ("everyone
writes it", "that's the whole replacement", "the meeting was never the point"): that is a claim they did not make, so it
is a `{{blank}}` or it is left out.

**3. Clean it up.** Run the draft through `/linkedin-cleanup` before showing it. Every
post from this skill ships cleaned up. That is not an optional extra step, it
is the reason the draft is worth reading.

**4. Print the block.** Before you show it, read each line against what they
told you. Every line is their words, worked out from them (with the sum shown),
a `{{blank}}`, or one of your joining lines; anything else comes out. Under the
block, list every line of yours, the hooks you reworded included, as one line
that starts "My wording:" and quotes each of those lines, and says nothing about
the others. The message that
shows a draft holds only these, in this order: the hooks (first draft only), the
post, the block below, that list, the line on where the voice came from (first
draft only, when they had no past posts), the files line when you saved a file
for them (in the main page's words, exactly; a working file you made to run a
tool is never named), and its one ask. Nothing else: never "everything else is
yours", "the rest is your facts", "your facts in your words" or "I added nothing",
never a note on why it is short, never a figure or past
posts that would help, never how long it will be once a blank is filled. A file you name comes with its text
shown here to copy. Then the post, copy-ready, in a fenced
block, exactly as it should be pasted. Then, underneath:

```
POST READY
hook:      #17 Time Anchor
length:    1,140 characters
cleanup:   6 stock phrases swapped, 0 sentence shapes left
post at:   Tuesday 8:15am ET (from your plan)

Reply "yes" to log it, or tell me what to change.
```

That line is the only thing the message asks. If you still need something from them (a `{{blank}}`), ask for that
alone instead, and offer the log once it is answered.

Every line in that block is this post's own. The `cleanup:` line comes from the
cleanup's report; where it could not run, it reads "checked by hand" with the
same two counts, and gives no reason.
The `post at:` line comes only from their plan; with no plan, leave it out.

**A short draft asks for the next part of the story.** When the length you counted is under 400 characters, the
message's one ask is not the log line. It is the first of these three they have not already answered, in these
words, then: or say "yes" to keep it as it is.

1. **What happened next?** (the result)
2. **What would you tell someone in the same spot?** (their point, in their words: it becomes the turn)
3. **Who do you most want to read this?** (their reader: it shapes the closing question)

Their answer goes into the next draft in their own words. Ask each once. Each answer is also a note about them:
keep it in `voice.md` (the result under "Proof I can use", their point under "My positions", their reader under
"Who I am writing for"), so the next post, their profile and their comments use it without asking again.

**5. Never publish.** This skill produces text. The user posts it. On "yes",
append the post to `~/.claude/linkedin/log.md` with the date, the hook used
and the first line, so `/linkedin-audit` has a history to work from later.
Where you cannot keep a file, give that line and their notes as one block, and
say only "Save this block: it is your log line and your notes." Never a word
about a file you could not write. End that message on one next step, as its one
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
  links. Put the link in the first comment and say so in the receipt.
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
