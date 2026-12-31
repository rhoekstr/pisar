# Changelog

## Unreleased

- **Calmer letters.** Pen flags, diamond dots, thorns and kicked feet are gone. `d p q þ` have flat feet, `6 9` have open tails, `5` has a wide flat top, `c` is more open, and dots are square.
- **One set of capitals.** The Old English capitals are removed, along with the `calt` and `ss01` features that swapped them. The characters are the same, and there are far fewer drawings per style.
- **Pisar Fixed,** a fixed-width family with the same characters in the same four styles, for code and tables. It is on the specimen page and in the playground.
- **Device check page** added at `/check/` in the playground. It measures letter widths on the device you open it on and asks seven short questions. [Platform checks](docs/platform-checks.md) lists what to test.
- **Windows check:** a GitHub workflow, started by hand, that opens the device check page in Edge, Chrome and Firefox on Windows and keeps the pictures. Every width it measures was exact in its first run.
- **The last Latin-1 signs:** `¤ ¦ ¨ ª ¬ ¯ ² ³ ´ µ ¸ ¹ º ¼ ½ ¾`, in both families. Each style now has 354 drawings.
- **A more open `8` in Pisar,** because the old top was narrow, most of all in bold. This gave back some of the gain against `B`: 95.1, against 94.1 before this change and 96.4 in 0.2. It is also closer to `0`, at 99.2.
- **Letters easier to tell apart.** `e` is more open, `Q` has a longer tail, tall letters rise further above the capitals, the dots of `i j` sit higher, and `I` has wider bars.
- The specimen page in `tester/` uses the off-white colors too.
- `&` no longer runs into the letter after it, and bold `. , : ;` sit on the baseline.
- No width, line height or spacing changed. The average lookalike score fell from 94.8 to 93.8, but `i j` rose by 0.7 and `n u` by 0.8.
- Accented letters added for Western and Central European languages (Latin-1, Latin Extended-A and the Romanian `Ș ș Ț ț`), plus the low quotes `‚ „`. The line height did not change.
- Interface symbols added: `… € £ ¥ ¢ © ® ™ ° × ÷ ± − ≤ ≥ ≠ § ¶ « » ‹ › ¡ ¿`, ten arrows, check and cross.
- Font playground added: a typewriter-themed page for comparing fonts side by side, with blur, lookalike scores, a computer reading test and short lessons. The test uses our own copy of Tesseract.js in `playground/tesseract/`, so the page contacts no other site.
- The playground now looks like the [project page](https://awrylabs.com/pisar.html): heavy off-white paper and typewriter marks. Its header and footer follow the other awryLabs apps: the name, an awryLabs link, and links to the project page, privacy page and source.
- You now type directly on the playground's sheets, and the separate text box is gone. Its controls take less room.
- **Catch the letter**, a game in the playground: a letter flashes, you say what it was, and you find out right away. Choose 12 to 60 turns, replay a letter, and get a new random set of letters each game. The results show which letters you mixed up in each font. Scores stay in the browser.
- **A small book of letters** replaces the playground's history lessons: six spreads with real pages, from Gutenberg to a 1929 reading machine.
- Shorter, plainer notes in the playground, device check page, specimen page and README.
- The device check page no longer jumps on a phone when you press **Copy results**.
- Contributor guide added in `CONTRIBUTING.md`.
- The README's pictures show the current letters on off-white, and `tools/proof.py` now draws them.
- `1 0 8 B a` redrawn to lower their lookalike scores. All five M1 targets were met in Regular. The more open `8` now puts `B8` 0.1 over its target. `t` and `1` became more alike.
- Smoother joins in `r y m g @ V W K Y`. Lighter `M` and `N`.
- More room in bold around the dots of `i j ! ?`, the dot in `0`, double quotes and `%`.

## 0.2 (December 26, 2026; packaged December 27)

- Named Pisar (the working name was Awry Gothic) and licensed under the SIL Open Font License 1.1.
- Font files marked as free to embed, to match the license.
- Old English capitals, with plain capitals swapped in for acronyms.
- Bold, italic and bold italic on the same widths as regular.
- `1 2 5 7` redrawn as single outlines, and corners softened throughout.
- Curly quotes made smaller. The two halves of the double quotes used to be fused.
- One underline thickness for all styles.
- Cleaner font tables: old Mac names removed; code pages, `gasp`, `prep` and `STAT` added.

## 0.1 (December 26, 2026)

- First draft: 103 characters, one weight, 6-unit grid.
