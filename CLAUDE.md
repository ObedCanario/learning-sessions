# Private podcast feeds

Text → styled script → TTS MP3 → `feed.xml` → git commit/push → GitHub Pages → Apple Podcasts.

## Shows ("albums")
Each show is its own Apple Podcasts subscription with its own feed:
- Root folder = **Learning Sessions**: https://obedcanario.github.io/learning-sessions/feed.xml
- `aristotle/` = **Aristotle** (serial; season = book number, episode = chapter):
  https://obedcanario.github.io/learning-sessions/aristotle/feed.xml
  Works so far: Physics II.3 (S2 E3, before Ethics) and Ethics III (S3 E1–12). Titles carry the
  work name ("Physics II · 3 — …"). If two works share a book number, pick a new scheme first.

- `software-engineering/` = **Software Engineering** (serial; season = topic/series, episode = part):
  https://obedcanario.github.io/learning-sessions/software-engineering/feed.xml
  S1 = Structured Analysis (4 parts). v2 (2026-11-26) was redone with the learning-series procedure: our own plain-English
  source, diagrams walked through with one pizza-shop example. The user's write-up is kept in `sources/structured-analysis-original.md`.
  S2 = Software Architecture (4 parts). The user gave the raw Wikipedia text, so the plain-English
  source (`sources/software-architecture.md`) was written by us, and the reader text is also FRE 60–70.
  Episodes use hooks and open loops (a cold-open teaser paid off later), and the series stays under an hour.
  The commentary uses this podcast tool as a running "lab" example; keep its facts true to the code.

- `categories/` = **Categories** (serial; one season, episode = chapter 1–15). The user wants to hear it before the Metaphysics.
  First show in the approved breathing cadence (`styles/rohn-study-breath.md`). Plain English in `sources/categories.md`, from Edghill (the user's paste).
  Feed: https://obedcanario.github.io/learning-sessions/categories/feed.xml

- `metaphysics/` = **Metaphysics** (serial; season = book number, episode = chapter): samples only so far, not published.
  The user said (2026-12-30) not to start the books yet: write no more scripts and record no more chapters until they say so.
  Books I, VI, IX and XII in plain English in `sources/metaphysics-<n>.md` (from Ross, book-study procedure).
  New works get their own show like this one.
  Use `styles/rohn-study-breath.md` for it: a slower reader (-16%) with a 2-second breath between thoughts, from the user's Deepstash videos,
  approved by ear 2026-12-30. Published shows keep `rohn-study`; don't redo them.
  Feed once published: https://obedcanario.github.io/learning-sessions/metaphysics/feed.xml

Use `./pod --show <folder> ...` for any show other than the root one.
New show: `./pod new-show <folder> --title "Title" [--serial]`, then
`.venv/bin/python make_cover.py <folder> --subtitle "..." [--colors R,G,B:R,G,B]` (give each show its own colors).
When the user says "album", make or reuse a show. Use seasons for books or parts inside it.

## When the user sends "<style>" + text
1. Read `styles/<style>.md` (body = writing guide). If it doesn't exist, create one modeled on
   `styles/jim-rohn.md`. For a real person's style, emulate the delivery only: never claim to be
   them or invent quotes attributed to them.
2. Rewrite the text into a spoken script. Keep all the substance. Save it to `<show>/scripts/<slug>.md`.
3. `./pod [--show s] publish <script> --title "..." --style <style> --description "..."`
4. Report title, duration, and the feed URL.

## When the user wants a text kept intact (book read in full + commentary)
Follow `procedures/book-study.md` (golden sample: Ethics III). It covers turning the book into plain English, analogies,
commentary, checks, and publishing, and quotes the user's original prompts. `book_text.py` fetches the original translation and compares a
plain-English version with it. Don't redo the Ethics III episodes. In short:

Use `styles/rohn-study.md`. Save the source verbatim to `<show>/sources/<name>.md` with
`Chapter N: Title` lines. One script per chapter, with front matter
(`title, slug, season, episode, style, source, chapter, description`). Insert the original text only with
`{{read a-b}}` (paragraph numbers within the chapter), never by retyping it. Then:
- `./pod --show s check <scripts...>` must say INTACT for each script, and host FRE should be in
  the user's target (Aristotle: host 60–70, reader easier at 72–87).
- Publish in chapter order so dates and episode numbers line up.

## When the user sends a hard text or URL to learn ("plain English", "first principles", "MrBeast style")
Follow `procedures/learning-series.md`. It is the user's preferred format (golden sample:
Software Engineering S2). Plain-English source written by us, FRE 60–70 for both voices, hooks and open loops,
a challenge each week, a cliffhanger bridge, and the series under the user's time cap.

## Script syntax
- blank line = paragraph pause · `# Heading` = spoken + section pause · `---` = section break
- `[pause]` / `[pause 3]` = silence in seconds
- `> text` = read by the style's quote voice · `{{read 3-5}}` = verbatim source paragraphs (quote voice)
- Front matter `notes: host` = `[bracketed notes]` inside `{{read}}` text are read by the host voice
  (for user-supplied plain-English versions). A paragraph that is all **bold** = heading (section pause)
- `SAY` in podcast.py = spoken-only fixes for the reader voice (`&c.` → etcetera, `2:1` → two to one);
  sources stay verbatim

## Replacing an episode
`./pod [--show s] replace <slug> <script>`: same GUID and date (Apple treats it as the same
episode) and a versioned file (`<slug>-v2.mp3`) so apps re-download it.

## Other commands
`record <scripts...>` (records many scripts side by side into the cache, so `publish` only assembles them: use it for a whole book), `list`, `remove <slug>`, `feed` (rebuild from episodes.json), `preview <script> -o x.mp3` (audio
only), `check <scripts>` (includes + readability).

## Files and setup
- Per show: `podcast.json`, `episodes.json` (source of truth), `feed.xml` + `index.html`
  (generated), `episodes/` (MP3), `scripts/`, `sources/`
- TTS: edge-tts (free Microsoft neural voices). Voices: `.venv/bin/edge-tts --list-voices`
- **Voices are fixed by the user** (golden sample = Software Architecture as published): host
  `en-US-AndrewMultilingualNeural` -3% / +0Hz, reader `en-GB-RyanNeural` -8% / -2Hz
  (book studies from Categories on: -16% with breaths, same voice). Don't change or substitute them.
  The free service dropped Ryan (found 2026-12-30) and answers to his name with Oliver's voice, which the user rejected.
  `podcast.py` therefore stops if a voice isn't listed, and gets it from Azure Speech when a key is available:
  Keychain item `azure-speech-key` (or `AZURE_SPEECH_KEY`), region `eastus` unless `AZURE_SPEECH_REGION` is set.
  The free tier has 500,000 characters a month; a 4-part series uses about 20,000 for the reader. Never put the key in this public repo.
  The user wants this **free forever**: Azure resource `podcast-tts-f0-7k2q` must stay on tier Free F0, and `podcast.py`
  stops at 400,000 Azure characters a month (`AZURE_MONTHLY_CAP`). Don't raise the cap or change the tier.
  Set up and verified 2026-12-30: Ryan via Azure matches the published S2 E1 reader (same 22.26 s paragraph, near-identical timbre).
  The host is the same voice and settings too, but Andrew Multilingual's timing varies slightly from take to take (1-2% in length,
  also between two Azure takes), so a small difference from a published episode is normal. Azure is no closer; keep him on the free service.
- Setup: `python3 -m venv .venv && .venv/bin/pip install edge-tts pillow textstat` (needs ffmpeg)
- The free voice service sometimes drops requests for a while (2026-12-30). The tool keeps asking for the same voice, and finished paragraphs are
  kept in `~/.cache/podcast-tts`, so if a render stops, run the same command again and it resumes.
- Audio is 64 kbps mono (~0.5 MB/min). The GitHub Pages site limit is ~1 GB, so watch total size.

Feeds are unlisted, not secret: anyone with the URL can listen. They stay out of Apple's
directory because they were never submitted to Podcasts Connect. Do NOT set `itunes_block: true`:
Apple then refuses "Follow a Show by URL" ("server or feed could not be found").
