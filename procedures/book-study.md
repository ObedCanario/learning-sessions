# Procedure: book study (golden sample: Nicomachean Ethics, Book III)

Use this when the user wants a **whole book, or a book of a larger work, read in full** in plain
English with commentary, one chapter per episode. The **golden sample** is Aristotle, season 3:
- Source (the reader's text): `aristotle/sources/ethics-3.md`
- Scripts: `aristotle/scripts/ethics-3-01..12.md`
- Result: 12 episodes, 2 h 13 min in total, 7 to 22 minutes each, every reading INTACT

Read the source and at least scripts 01, 04, and 12 before writing a new book. Match their shape and tone.
**Never re-render or redo the Book III episodes.** They are a model for the writing only: their audio still has an
older host voice (Guy) that the user later rejected. All new episodes use the approved voices below.

| | Book study (this file) | Learning series (`learning-series.md`) |
|---|---|---|
| Source text | Every argument kept, in the author's order | Restructured, only the essentials kept |
| Reader reading ease (FRE) | **Easier: 72–87 per chapter, aim for about 80** | 60–70 |
| Host reading ease (FRE) | 60–70 (Book III: 67–70) | 60–70 |
| Length | Follows the chapter, no cap | Under a total cap |
| Tone | Calm, reflective, Rohn-style | MrBeast-style hooks and cliffhangers |

## Voices (approved by the user 2026-12-30; never substitute)
Style `rohn-study` already sets these:
- **Commentator (host):** `en-US-AndrewMultilingualNeural`, rate -3%, pitch +0Hz (free service)
- **Reader:** `en-GB-RyanNeural`, rate -8%, pitch -2Hz (Azure Speech, Free F0)

If the tool says STOPPED, tell the user. Don't work around it.

## 1. Get the text
- If the user supplies a plain-English version, **use it word for word**. Skip to step 3.
- Otherwise get the original and do step 2. This repo is public, so prefer a public-domain translation and don't commit
  a copyrighted one. Name the translation and its source in lines above the first `Chapter` line.
- Keep the book's own chapter divisions. One chapter is one episode, so the user can start anywhere.

## 2. Turn the book into plain English (the reader's text)
These rules were worked out from the finished Book III text. The prompt the user originally used for it was written in another
chat and isn't saved here. **If the user supplies that prompt, merge it into this step. Where the two differ, the prompt wins.**

Work one chapter at a time, with the original open beside you, paragraph by paragraph.

**Keep it complete**
- Keep every claim, argument, example, objection, and conclusion, in the author's order. This is a rewrite, not a summary.
- Add no ideas, opinions, or examples of your own. Keep the author's hedges ("probably", "it seems", "some people say").
- Keep the author's own voice ("as I said", "we"), and speak to "you" where the point applies to anyone.

**Make it plain**
- Start each chapter with `Chapter N: Short plain title`, then a paragraph starting **"The main point:"** that gives
  the conclusion in one or two sentences.
- One idea per sentence. Book III averages 9 to 13 words a sentence, and few sentences go over 25.
- Use everyday words. When a technical term matters, keep it and explain it the first time ("we give him a different
  label: he acted 'non-willingly'"). Then use the same word every time.
- Turn abstract nouns into people doing things. Not "actions performed under compulsion", but "it was forced on you".
- Ask the question before the answer: "What counts as forced?" "So what is choice?"
- Signpost the turns: "Now comes a harder case." "Here's why." "But if that were true..." "So, as we said..."
- Break a dense list of reasons into one short line each, after "Here's why." or with First, Second, Third. Keep them in one paragraph block.
- No emoji, arrows, tables, or symbols. Everything has to work by ear.

**Analogies in the reader's text: only the author's own**
- Keep every image and example the author gives, and make it easy to picture: "Picture a strong wind blowing you somewhere."
- Unpack a compressed image in a sentence or two, so the listener sees the picture *and* what it stands for.
- Explain names, myths, and old customs in a short **[bracketed note]** right after them. Notes give background facts only:
  "[A crane is a bird with a very long neck.]" Book III has 7 in the whole book.
- **New modern analogies never go here.** They belong to the commentator (step 3), so the listener always knows
  what the author said and what we added.

**Check it against the original**
- Reread the original line by line against the plain version. Fix anything missing, added, softened, or made stronger than the original.
- `./pod check` can't do this. INTACT only proves the episode reads our source file in full, not that the source is faithful to the book.
- Tell the user about any passage where the meaning is disputed or you weren't sure.

Save it as `<show>/sources/<work>-<book>.md`, with a blank line between paragraphs.

## 3. Write the commentary (one script per chapter)
Front matter: `title, slug, season, episode, style: rohn-study, source, chapter, description`.
Book III's titles look like `Ethics III · 4 — What We Wish For`. Follow the commentary rules in `styles/rohn-study.md`.

**Shape of every episode**
1. Title line: "Aristotle. Nicomachean Ethics, Book Three. Chapter four: what we wish for."
2. The chapter's big question, and why it matters in the listener's life. `[pause 1.5]`
3. "So here is what to listen for": 2 or 3 things, then "Let's hear it from Aristotle."
4. Readings and commentary in turn. Each `{{read a-b}}` covers 1 to 5 paragraphs, and a chapter has 3 to 9 readings.
   Stop where an idea is complete, not at fixed intervals.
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

Also: never put words in the author's mouth, never claim to be Jim Rohn or invent quotes, and let easy passages play without comment.
In Book III the commentary is a little over half of all the words (9,953 host, 8,725 reader).

## 4. Check
- `./pod --show <s> check <scripts...>`: every script INTACT, **reader FRE 72–87**, **host FRE 60–70**.
- Reader too hard (under 72): split sentences and swap long words. Too easy (over 87): join a few choppy ones.
  Never drop an idea to improve the score. If a chapter can't reach 72 without losing meaning, leave it and tell the user.
- Host too easy (over 70): merge short sentences and use more precise words. Don't make every line short and punchy.
- Estimate the length: total words divided by about 132 words a minute.
- Azure use: a book the size of Book III uses about 85,000 of the 400,000 characters the tool allows each month
  (the tool counts request markup too), so up to four a month.

## 5. Publish
- Aristotle goes in the `aristotle` show: season = book number, episode = chapter. **Before publishing, check that no other work already uses
  that season number** (Physics II is season 2). If one does, agree a new numbering with the user first.
- Another author gets a new show with its own cover (see CLAUDE.md).
- Render chapter 1 first and send it to the user. Continue once they're happy with it.
- Publish in chapter order: `./pod --show <s> publish <script>`. Then check that the feed has the right number of episodes.
- Report a table (episode, title, length), the reading-ease ranges, anything uncertain in the plain-English text, and the feed URL.
