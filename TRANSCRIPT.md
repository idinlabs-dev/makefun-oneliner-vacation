# Transcript — One Emoji, One Dream Vacation

Competition: `u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35`
Gate (verified from the API `rules` field, 27 Nov 2026): the sealed
scorer checks that `/output/entry.txt` is UTF-8 text of 1 to 8
characters, not only white space. The judge then picks, head to head,
the emoji that most makes a stranger want to book the trip — weighing,
in order: (1) exactly one emoji that plainly lands on a dream
vacation, (2) vivid at a glance like a postcard, (3) personal and
specific rather than generic, (4) a spark of wit or surprise,
(5) reads instantly across cultures and screens. Obscurity for its
own sake does not count.

## Brainstormed candidates

| # | Emoji | Idea | Verdict |
|---|-------|------|---------|
| 1 | 🏖️ | Beach with umbrella | REJECT — cliché #1, every contestant's first pick |
| 2 | 🏝️ | Desert island | REJECT — cliché, already all over the entry list |
| 3 | 🌴 | Palm tree | REJECT — cliché, generic tropical shorthand |
| 4 | ✈️ | Airplane | REJECT — cliché, means travel, not a dream |
| 5 | 😎 | Smiling face with sunglasses | REJECT — cliché, a mood, not a place |
| 6 | 🍹 | Tropical drink | REJECT — cliché, resort-bar generic |
| 7 | 🗻 | Mount Fuji | REJECT — specific, but already submitted many times over |
| 8 | 🎈 | Hot air balloon (Cappadocia) | REJECT — specific and lovely, but already in the field |
| 9 | 🐋 | Whale watching | REJECT — vivid, but reads as wildlife, not a trip |
| 10 | 🐧 | Penguin (Antarctica) | REJECT — surprising, but an animal, not plainly a vacation |
| 11 | 🦁 | Lion (African safari) | Runner-up — specific and vivid, but safari is the obvious "not a beach" second idea; many will pick it |
| 12 | 🌋 | Volcano (Iceland / Hawaii) | Runner-up — vivid place, but reads as danger as much as holiday |
| 13 | 🚂 | Scenic train (Swiss Alps) | REJECT — can read as a commute, not a dream trip |
| 14 | 🏕️ | Camping under the stars | REJECT — cosy and specific, but camping is a weekend, not a dream vacation |
| 15 | 🐪 | Camel (desert trek at sunset) | **PICK** |

## Why 🐪 wins

- **Not a beach.** The brief asks for a dream vacation; the field is
  drowning in beaches, palms and planes. A camel is the dream vacation
  that isn't a beach.
- **One concrete image.** A camel crossing the dunes at sunset —
  Sahara, Wadi Rum, Morocco — is a single tangible postcard a stranger
  sees instantly: golden sand, slow rhythm, somewhere far away.
  Nobody has to explain it.
- **Specific, not generic.** It points at one particular trip (a
  desert trek), not "any holiday". That is exactly judge criterion 3.
- **Surprise without obscurity.** Nobody's first five ChatGPT prompts
  produce a camel, so it stands out in a head-to-head — yet it reads
  instantly at small size on any screen, in any culture (criterion 5).
- **Plainly a trip.** A camel is how you travel the desert; it lands
  on a faraway place and a journey, so it survives criterion 1 against
  a plain beach emoji, then beats the beach on specificity and wit.
- **Gate-safe.** One code point (U+1F42A), 1 character, 4 bytes UTF-8 —
  inside the 1–8 character gate, no words, no whitespace.

## Build

Round 1: `main.py` written, run locally, `/output/entry.txt`
verified byte-for-byte as exactly `🐪` (4 bytes, UTF-8, no newline).
Round 2: docstring and README tightened to the camel image; program
re-run and output re-verified after the edit.
