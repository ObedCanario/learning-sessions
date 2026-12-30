# Procedure: book study (golden sample: Nicomachean Ethics, Book III)

Use this when the user wants a **whole book read in full** in plain English with commentary, one chapter per
episode. It is written so that "make Ethics Book IV" is enough to start. The **golden sample** is Aristotle, season 3:
- Reader's text: `aristotle/sources/ethics-3.md` · Scripts: `aristotle/scripts/ethics-3-01..12.md`
- Result: 12 episodes, 2 h 13 min in total, 7 to 22 minutes each, every reading INTACT

Read the reader's text and at least scripts 01, 04, and 12 before writing a new book. Match their shape and tone.
**Never re-render or redo the Book III episodes.** They are a model for the writing only: their audio still has an
older host voice (Guy) that the user later rejected. All new episodes use the approved voices below.

**The whole path:** original translation → plain-English text → commentary scripts → checks → audio → feed.

| | Book study (this file) | Learning series (`learning-series.md`) |
|---|---|---|
| Source text | Every argument kept, paragraphs in the author's order | Restructured, only the essentials kept |
| Reader reading ease (FRE) | **Easier: 72–87 per chapter, aim for about 80** | 60–70 |
| Host reading ease (FRE) | 60–70 (Book III: 67–70) | 60–70 |
| Length | Follows the chapter, no cap | Under a total cap |
| Tone | Calm, reflective, Rohn-style | MrBeast-style hooks and cliffhangers |

## Voices (approved by the user 2026-12-30; never substitute)
Style `rohn-study` already sets these:
- **Commentator (host):** `en-US-AndrewMultilingualNeural`, rate -3%, pitch +0Hz (free service)
- **Reader:** `en-GB-RyanNeural`, rate -8%, pitch -2Hz (Azure Speech, Free F0)

If the tool says STOPPED, tell the user. Don't work around it.

## The user's own prompts (exact words, typos included)
These are the requests that produced Book III. They are the standard to meet. Where a rule below seems to conflict with them, the prompts win.

**Plain English, first pass** (2026-11-24, sent with the original translation):
> Change the feasibility score of this to 60-70, send it here in this chat so I can use the audio function and hear you read it aloud. Do not lose a drop of meaning

**Plain English, second pass** (this one made the text the podcast uses):
> Do another version, where you make it as plain, and human digestible as possible. Specially things like the metaphors, like stone was pumice. Make the order of the sentences be easily understandable by all, while keeping the same meaning.

**Both passes in one prompt** (2026-11-25, how the user asked for Physics II.3). **Use this one for new books:**
> Change the readability score to 60-70, do not drop or lose or change the meaning. Make it as plain and human digestible as possible, specially things like metaphors. Make the order of the sentences be easily understandable by all, while keeping the same meaning:

**The podcast** (2026-11-24, sent with the plain-English text):
> Turn this into a jim rohn, motivational sounding podcast. It shall remain intact, I want to just listen to aristotles reading. But i want it distilled in a way that the knowledge sticks to me, andmakes me understand it and grasp it fully. I want you to make a podcast album called aristotle, and in that album you will put the this book, which is the Ethics lll. I want it divided by its chapters, so I can start at any chapter of these. The readibility score is 60-70, and the metaphors are broken down to be more digestible. If it can have an even more first principle approach comentary on it, it would be great. Almost as if deglossing and digesting what aristotles is saying even further when its meaningful or a core. idea.

**About the number:** the prompts say 60–70, but the plain-English texts were never machine-checked and really measure 72–87.
On 2026-12-30 the user chose to **keep that easier level for the reader**. The 60–70 target applies to the commentator.

## 1. Get the original
The user's text was W. D. Ross's translation from the Internet Classics Archive, word for word. Fetch other books from the same place:
```
.venv/bin/python book_text.py fetch https://classics.mit.edu/Aristotle/nicomachaen.4.iv.html aristotle/sources/originals/ethics-4.txt
```
- Ethics pages end in `1.i`, `2.ii`, `3.iii` ... `10.x`. The index of every work is https://classics.mit.edu/Browse/browse-Aristotle.html
- Compare the chapter count it prints with the table, or for another work with the site or another edition. Long works can span several pages.
- `sources/originals/` stays out of git. Don't use modern translations that are still in copyright: this repo is public.
- **Never work from a web page summary.** The first Physics version was, and it needed five corrections and one invented line removed.
- The online text has small typos ("temrate", "things be ought"). Read through them, don't copy them.
- If the user supplies a plain-English version, use it word for word and go to step 3. Leave out only chat wrapping
  ("What changed", "Next actions", a repeated title), and tell the user what was left out.

| Ethics book | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Chapters | 13 | 9 | 12 | 9 | 11 | 13 | 14 | 14 | 12 | 9 |
| Original words | 8,360 | 5,898 | 9,586 | 8,880 | 9,466 | 6,495 | 9,827 | 8,836 | 8,473 | 9,139 |
| Rough audio length | 2:05 | 1:25 | done | 2:10 | 2:20 | 1:35 | 2:25 | 2:10 | 2:05 | 2:15 |

## 2. Turn the book into plain English (the reader's text)
Work one chapter at a time with the original open, paragraph by paragraph. Do both passes: first make it plain without losing anything,
then go through again for the metaphors, references, and sentence order.

**Keep it complete**
- Keep every claim, argument, example, objection, and conclusion. This is a rewrite, not a summary. Book III kept 91% of
  the original's word count, and every chapter kept 86% or more.
- Keep the **paragraphs** in the author's order. **Within** a paragraph, reorder freely: the point first, then the reason, then the example.
- Split long paragraphs. One paragraph makes one step of the argument.
- Add no ideas, opinions, or conclusions. Keep the author's hedges ("probably", "it seems", "some people say").
- Keep the author's own voice ("as we said"), and use "you" where the point applies to anyone.

**Make it plain**
- Start each chapter with `Chapter N: Short plain title` (Ross only has numbers, so write the title), then a paragraph starting
  **"The main point:"** that gives the conclusion in one or two sentences.
- One idea per sentence, mostly 9 to 13 words. Few go over 25.
- Turn abstract nouns into people doing things. Ask the question before the answer: "What counts as forced?"
- Signpost the turns: "Now comes a harder case." "Here's why." "But if that were true..." "So, as we said..."
- For a numbered or dense list, name each item: "First: the citizen soldier." "Sight:" "Hearing:" "Smell:"
- When a term matters, keep it, define it on first use, and use the same word every time
  ("temperance, which means self-control with pleasures").
- No emoji, arrows, tables, or symbols. Everything has to work by ear.

**How Book III did it** (original → plain):

| Move | Ross | Book III |
|---|---|---|
| Unpack an image that needs outside knowledge | "a stone was pumicestone" | "You might think a stone is pumice, a light, harmless stone, when it is really a heavy one." |
| Say what the picture stands for | "a pointed spear had a button on it" | "You might think a spear has a safety cap on its point, like a practice spear, when it really has a sharp tip." |
| Abstract to concrete | "the cause is in the external circumstances and the agent contributes nothing" | "the cause comes from outside you, and you add nothing to it" |
| Swap an old word, keep the thing | draught, asses, ox | medicine, donkey, cow |
| Explain a name in a note | "as Merope did" | "as Merope does in an old story. [She almost kills her son because she doesn't recognize him.]" |
| Poetry into plain speech | "Afraid was Tydeides, and fled from my face." | "Diomedes was scared and ran from me." |
| Verdict into plain words | "Is not this absurd, when one and the same thing is the cause?" | "That's silly, since the same cause leads to both." |

**Analogies in the reader's text: only the author's own**
- Keep every image and example the author gives, and make it easy to picture. A few words saying what a thing is ("a light, harmless stone") are fine.
- Put background facts about names, myths, and customs in a short **[bracketed note]** right after them. Book III has 7 in the whole book.
  Anything you add that isn't in the original goes in brackets. (Book III slipped once: chapter 8 calls the Sicyonians "a weaker army" outside
  the brackets, and Ross doesn't say that.)
- Check the facts in a note. Don't write them from memory if you're unsure.
- **New modern analogies never go here.** They belong to the commentator (step 3), so the listener always knows
  what the author said and what we added.

**Check it against the original**
1. Run `.venv/bin/python book_text.py compare <original> <plain>`. It shows how much was kept, the reading ease, long sentences, and
   any name that disappeared. Look into every `!`. A replaced name can be fine (Tydeides became Diomedes).
2. Then compare the meaning, which no tool here can do. List every claim in the original, find each one in the plain version, and
   then go the other way: every plain sentence must come from the original or be in brackets. Look hardest at who did what, negatives,
   "always" against "usually", and comparisons. For a whole book, give this to a fresh agent that didn't write the text.
3. Tell the user about any passage where the meaning is disputed or you weren't sure.

`./pod check` doesn't do this. INTACT only proves the episode reads our text in full, not that our text is faithful to the book.

Save it as `<show>/sources/<work>-<book>.md`, for example `aristotle/sources/ethics-4.md`. Put the translator and URL on lines starting with `#` above
Chapter 1, and a blank line between paragraphs.

## 3. Write the commentary (one script per chapter)
Follow the commentary rules in `styles/rohn-study.md`. Save as `aristotle/scripts/ethics-4-01.md`, with this front matter:
```
---
title: Ethics III · 4 — What We Wish For
slug: ethics-3-04-what-we-wish-for
season: 3
episode: 4
style: rohn-study
source: aristotle/sources/ethics-3.md
chapter: 4
description: One or two sentences on the chapter's question. Full chapter read, with commentary.
---
```

**Shape of every episode**
1. Title line: "Aristotle. Nicomachean Ethics, Book Three. Chapter four: what we wish for."
2. The chapter's big question, and why it matters in the listener's life. `[pause 1.5]`
3. "So here is what to listen for": 2 or 3 things, then "Let's hear it from Aristotle."
4. Readings and commentary in turn. Each `{{read a-b}}` goes on its own line with a blank line before and after, and covers 1 to 5 paragraphs.
   A chapter has 3 to 9 readings. Stop where an idea is complete, not at fixed intervals.
5. "So let's put the chapter together": 3 or 4 core ideas, one line each, with `[pause 1.5]` or `[pause 2]`.
6. "Here is a practice for this week": one small action, tied to the chapter's main idea.
7. One or two lines leading into the next chapter. The last chapter looks back over the whole book instead.

**How to make each core idea stick**
Use the steps that fit. Don't force all five on every passage.
1. **Say what he just said** in one plain sentence, faithful to the text.
2. **First principle:** ask "why would that be true?" and rebuild it from something obvious.
   (Praise and blame: "Nobody congratulates the rain for watering the garden.")
3. **Unpack the author's metaphor:** name the picture, then what each part stands for.
   (The good person as a ruler: a carpenter doesn't argue about a board's length, they hold it up to a reliable ruler.)
4. **Add one modern analogy or example** from work, money, health, family, or habits.
   (Forced acts: "transported, like a package on a delivery truck." Pleasure: "scrolling your phone at midnight.")
   Use one good one, not three. It must match the logic of the idea, not just the topic. Check where it breaks down.
5. **One line to remember**, then `[pause 2]`. ("Decide where your lines are on a calm day.")

Also: don't repeat what the plain text already explains, never put words in the author's mouth, never claim to be Jim Rohn or invent quotes, and
let easy passages play without comment. In Book III the commentary is a little over half of all the words (9,953 host, 8,725 reader).
Short chapters need relatively more: chapter 4 has 631 host words for 313 reader words.

**Bracketed notes:** in Book III the reader reads them, as part of the text. With `notes: host` in the front matter the commentator reads them instead,
as in Physics II.3. For new books follow Book III unless the user asks otherwise, and don't put a note in the middle of a sentence.

## 4. Check
- `./pod --show aristotle check aristotle/scripts/ethics-4-*.md`: every script INTACT, **reader FRE 72–87**, **host FRE 60–70**.
- **Expect the first commentary draft to be too easy.** It was every time so far (Ethics chapter 1 scored 87, Physics 81). Merge short sentences,
  write fuller ones, and use more precise words. Keep a few short lines for rhythm.
- Reader too hard (under 72): split sentences and swap long words. Too easy (over 87): join a few choppy ones.
  Never drop an idea to improve the score. If a chapter can't get there without losing meaning, leave it and tell the user.
- Check that the reader word count matches the chapter's word count. A mismatch means lines are going to the wrong voice.
- Length: total words divided by about 132 words a minute.
- Azure use: a book the size of Book III uses about 85,000 of the 400,000 characters the tool allows each month
  (the tool counts request markup too), so up to four a month.

## 5. Order of work and publishing
1. Fetch the original, write and check the plain English for the whole book.
2. Write chapter 1's script and tune it into range. `./pod preview` it and **send it to the user**. Continue once they're happy with it.
3. Write the remaining scripts in batches of 3 or 4, checking after each batch.
4. Publish in chapter order, in the background, one after another. Use `--no-push` on all but the last, so there is one upload:
   `./pod --show aristotle publish aristotle/scripts/ethics-4-01.md --no-push`. Book III took about 20–25 minutes to render.
   For a brand-new show, push after episode 1. Until then its feed doesn't exist and Apple says "unable to follow".
5. Check that the live feed has the right number of episodes and one MP3 loads. Offer finished chapters as MP3s if the user wants to start early.
6. Report a table (episode, title, length), the reading-ease ranges, anything uncertain in the plain-English text, and the feed URL.

**Numbering:** season = book number, episode = chapter. **Seasons 2 and 3 are in use** (Physics II is season 2, Ethics III is season 3), so Ethics I and IV–X
are free, but **Ethics II would mix with Physics II**. Agree a new numbering with the user before publishing it, or any other work whose book number is taken.
Another author gets a new show with its own cover (see CLAUDE.md).
