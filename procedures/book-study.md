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
Style `rohn-study` (Ethics III) sets these:
- **Commentator (host):** `en-US-AndrewMultilingualNeural`, rate -3%, pitch +0Hz (free service)
- **Reader:** `en-GB-RyanNeural`, rate -8%, pitch -2Hz (Azure Speech, Free F0)

New books use `rohn-study-breath` (approved 2026-12-30): the same two voices, with the reader at -16% and 2-second breaths.

If the tool says STOPPED, tell the user. Don't work around it.

## The user's own prompts (exact words, typos included)
These are the requests that produced Book III. They are the standard to meet, and they win over
the rules below, **with one exception: the reader's reading level is 72–87, not 60–70** (the user's later decision, explained under the prompts).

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
- Keep every claim, argument, example, objection, and conclusion. This is a rewrite, not a summary. Not counting
  "The main point:" paragraphs, Book III is 88% as long as the original, and each chapter is between 80% and 99%.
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
- When a term matters, define it on first use and use the same word every time, across books. Follow the word list below.
- Say "person" rather than "man" for people in general. Use "they", or "he" where a passage follows one imagined character.
- An argument the author puts in someone's mouth can become a short quote ("Some people might say: ..."), if it says only what the original says.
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

**Word list** (what Book III settled on; add to it with each new book so the terms never drift):

| Ross | Our word |
|---|---|
| voluntary / involuntary | willing / unwilling ("non-willing" when there is no regret) |
| state of character | character, or character trait |
| the mean | the middle, or middle point |
| base / noble | shameful (or bad) / noble |
| good man | good person |
| appetite | desire, or craving |
| passion (the angry kind) / passions | rage / feelings |
| deliberation | thinking it over, thinking it through |
| rational principle, the rule | reason, or good reasoning |
| particulars | the specific facts |
| continent / incontinent | having strong willpower / weak willpower |
| rash | reckless |
| temperance | temperance, "which means self-control with pleasures" |
| self-indulgence | self-indulgence, "which means overdoing pleasures" |

**Categories word list** (from Edghill):

| Edghill | Our words |
|---|---|
| equivocal / univocal / derivative | share only a name / share a name and a meaning / named after something |
| predicable of / present in a subject | said of / in a subject |
| species / genus / differentia | kind / wider kind / difference |
| primary / secondary substance | the same words |
| variation of degree | a more and a less |
| discrete / continuous | separate / continuous |
| relatives / correlative | relatives / partner that points back |
| habit / disposition | habit / condition |
| affective quality / affection | the same words, with a note |
| contraries / intermediate | contraries / something in between |
| positive / privative | having / lacking |
| affirmation / negation | saying yes / saying no |
| prior / simultaneous | before / together |

**Metaphysics word list** (Books I, VI, IX, XII):

| Ross | Our word |
|---|---|
| Wisdom | wisdom |
| art / artist | skill / skilled person ("art" only in "mathematical arts") |
| substance | substance, with a note at first use in each book: a thing that exists in its own right, like a person or a horse |
| essence, substantial reality, the "what" | essence, or what a thing (really) is |
| matter, substratum | matter, or the stuff (thing) underneath |
| Forms / Ideas | Forms / Ideas (capital letters; the same thing) |
| participation / imitation | sharing / imitating |
| source of movement, moving cause | what starts the movement |
| final cause, that for the sake of which | purpose, or end |
| principle, originative source | principle, or starting point, or source |
| potency, potentially | potential, potentially (or "power" when it's a doer's power) |
| actuality, complete reality | the actual, actuality, fully real |
| accidental | by accident, accidental: what a thing just happens to be |
| qua X | just as X; "seen as something else" for "qua other" |
| being qua being | being, just as being |
| contrary / privation | contrary or opposite / the lack of it |
| sensible things | the things we (can) sense |
| the infinite, the unlimited / the dyad | the unlimited (or infinite) / the pair |
| the intermediates | the things in between |
| theoretical, practical, productive science | science that aims at understanding, at doing, at making |
| natural science, physics / natural philosophers | the science of nature / philosophers of nature |
| incommensurable diagonal | the diagonal can't be measured by the side |

In Book I chapter 9, "we" means "we followers of Plato". The MIT text has typos and dropped words in all four books: compare Books I and VI with the
1908 edition on Wikisource, and correct the others only where the argument makes the right word certain (IX.4 says "impossible" where the proof needs "possible").

Not settled yet: liberality, magnificence, and pride (Book IV), and justice terms (Book V). Book VII is mostly about continence, so check the
willpower wording there before writing. Tell the user which words you chose.

**Analogies in the reader's text: only the author's own**
- Keep every image and example the author gives, and make it easy to picture. A few words saying what a thing is ("a light, harmless stone") are fine.
- Put background facts about names, myths, and customs in a short **[bracketed note]** right after them. Book III has 7 in the whole book.
  Anything you add that isn't in the original goes in brackets. (Book III slipped once: chapter 8 calls the Sicyonians "a weaker army" outside
  the brackets, and Ross doesn't say that.)
- Check the facts in a note. Don't write them from memory if you're unsure.
- **New modern analogies never go here.** They belong to the commentator (step 3), so the listener always knows
  what the author said and what we added.

**Check it against the original**
1. Run `.venv/bin/python book_text.py compare <original> <plain>`, with `--chapter 4` to check one chapter while you work.
   It shows how much was kept, the reading ease, long sentences, and any name that disappeared. Look into every `!`. A replaced name can be fine (Tydeides became Diomedes), and so can a
   short chapter (Book III's 9 and 12 are about 80% and lose nothing), but only after you've read it against the original.
2. Then compare the meaning, which no tool here can do. List every claim in the original, find each one in the plain version, and
   then go the other way: every plain sentence must come from the original or be in brackets. Look hardest at who did what, negatives,
   "always" against "usually", and comparisons. For a whole book, give this to a fresh agent that didn't write the text.
3. Tell the user about any passage where the meaning is disputed or you weren't sure.

`./pod check` doesn't do this. INTACT only proves the episode reads our text in full, not that our text is faithful to the book.

Save it as `<show>/sources/<work>-<book>.md`, for example `aristotle/sources/ethics-4.md`. Leave a blank line between paragraphs, and start the file like this
(the tools skip the `#` lines):
```
# Plain-English version of Aristotle, Nicomachean Ethics, Book IV
# Made from the translation by W. D. Ross
# Original: https://classics.mit.edu/Aristotle/nicomachaen.4.iv.html

Chapter 1: Short plain title

The main point: ...
```

## 3. Write the commentary (one script per chapter)
**For every new book, use `style: rohn-study-breath`** (approved 2026-12-30, first used for the Categories). Lay out the plain English with one thought
per line, following the layout rules in that style file. Each new line is a 2-second breath. The commentary rules are the same.

Follow the commentary rules in `styles/rohn-study.md`. Save as `aristotle/scripts/ethics-4-01.md`, with this front matter:
```
---
title: Ethics III · 4 — What We Wish For
slug: ethics-3-04-what-we-wish-for
season: 3
episode: 4
style: rohn-study-breath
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
7. One or two lines leading into the next chapter.

**The last chapter of a book** adds a look back over the whole book between steps 5 and 6 ("And step back for a moment, to the whole of Book Three"),
and closes after the practice with "That completes Book Three...", a mention of the next book's subject if the text gives one, and a thank-you.
Write it last, after rereading the finished plain text of every chapter. Script 12 is the model.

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
Short chapters need relatively more: chapter 4 has 631 host words
for 313 reader words. About twice the reader's words is the ceiling, plus the look-back in a last chapter.

Check anything the commentary says about another chapter or book against its text ("he explains this in Book Seven"). If a chapter seems to
contradict an earlier one, say so and explain it. A listener going in order will notice.

**Bracketed notes:** in Book III the reader reads them, as part of the text. With `notes: host` in the front matter the commentator reads them instead,
as in Physics II.3. For new books follow Book III unless the user asks otherwise, and don't put a note in the middle of a sentence.

## 4. Check
- `./pod --show aristotle check aristotle/scripts/ethics-4-*.md`: every script INTACT, **reader FRE 72–87**, **host FRE 60–70**.
- **Expect the first commentary draft to be too easy.** It was every time so far (Ethics chapter 1 scored 87, Physics 81). Merge short sentences,
  write fuller ones, and use more precise words. Keep a few short lines for rhythm.
- Reader too hard (under 72): split sentences and swap long words. Too easy (over 87): join a few choppy ones.
  Never drop an idea to improve the score. If a chapter can't get there without losing meaning, leave it and tell the user.
- The reader ("quote") word count must equal the chapter's own word count, "The main point:" paragraph included. A mismatch means lines are going to the wrong voice.
- Scores are rounded: 71.7 counts as 72.
- Length: total words divided by about 132 words a minute.
- Azure use: a book the size of Book III uses about 85,000 of the 400,000 characters the tool allows each month
  (the tool counts request markup too), so up to four a month.

## 5. Order of work and publishing
1. Fetch the original, write and check the plain English for the whole book.
2. Write chapter 1's script and tune it into range. `./pod preview` it and **send it to the user**. Continue once they're happy with it.
3. Write the remaining scripts in batches of 3 or 4, checking after each batch.
4. `./pod --show s record <all scripts>` in the background records every paragraph side by side (the one-at-a-time way took over 10 minutes for one short
   episode when the free service was dropping requests). If it stops, run it again and it resumes. Publishing then only assembles the audio.
   Publish in chapter order, one after another. Use `--no-push` on all but the last, so there is one upload:
   `./pod --show aristotle publish aristotle/scripts/ethics-4-01.md --no-push`. Book III took about 20–25 minutes to render.
   For a brand-new show, push after episode 1. Until then its feed doesn't exist and Apple says "unable to follow".
5. Check that the live feed has the right number of episodes and one MP3 loads. Offer finished chapters as MP3s if the user wants to start early.
6. Report a table (episode, title, length), the reading-ease ranges, anything uncertain in the plain-English text, and the feed URL.

**Numbering:** one show per work, season = book number, episode = chapter. A book can be published in any order and gaps are fine
(Metaphysics starts with seasons 1, 6, 9 and 12). Slug: `<work>-<book>-<chapter>-<short-title>`, title: `Metaphysics I · 1 — <Title>`.
The older `aristotle/` show mixes Physics II (season 2) and Ethics III (season 3) and stays as it is. Before adding Ethics II or any other Ethics book,
ask the user whether the Ethics should get its own show too.
Another author gets a new show with its own cover (see CLAUDE.md).
