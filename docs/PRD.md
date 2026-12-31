# Pisar: design PRD

| | |
|---|---|
| Owner | Robert Hoekstra, Awry Labs |
| Status | Draft 0.2: two working families in four styles each, not ready for a 1.0 release |
| Date | December 30, 2026 |
| Next milestone | M3, platform checks |

Pisar is a Slavic word for "scribe", pronounced PEE-sar. The working name was "Awry Gothic" (see [D1](#9-open-decisions)).

## 1. Summary

Pisar is an original typeface for app and web interfaces. It has the plain, sturdy build of Franklin Gothic, with plain capitals and flat feet on a few letters that are easy to confuse. It is meant to stay readable for people with low vision.

Two ideas set it apart:

- **Widths on a grid.** Every character is a whole number of units wide, so letters realign often. `lll`, `ni` and `ft` each equal one `m`.
- **One width per character in every style.** Bold and italic take exactly the space of regular, so bolding a selected tab or button never moves the layout.
- **A fixed-width companion.** In Pisar Fixed, every character has the same width (see [M5](#8-roadmap)).

![Capitals in four styles](images/capitals.png)
![In an interface](images/interface-sample.png)

## 2. Goals and non-goals

**Goals**

1. Clear interface text from 12 px up, on phones and desktops.
2. Common lookalikes (`I l 1`, `O 0`, `B 8`, `S 5`, `rn m`) that can be told apart.
3. A calm, plain voice. A detail stays only if it helps tell letters apart.
4. Regular, bold, italic and bold italic that work with underline, strikethrough, superscript and subscript.
5. Crisp at any zoom. Fonts are the shipped product, and an SVG of every character is exported too.

**Non-goals for 1.0**

- Blackletter, or decoration that costs legibility
- Setting long books or articles
- Scripts beyond Latin
- Claims that the font improves reading for people with low vision (see [section 11](#11-evidence-and-its-limits))

## 3. Decisions already made

Robert's decisions are settled. Defaults were chosen during drafting and can change if there's a good reason, after asking Robert.

| Decision | Source |
|---|---|
| Draw from scratch, not from an existing font | Robert |
| Classic feel close to Franklin Gothic | Robert |
| Less stylized, with lookalikes that contrast as well as Courier New's | Robert, 2026-12-29 |
| Plain capitals only. This replaces his earlier choice of Old English capitals | Robert, 2026-12-29 |
| Each character must read as one smooth shape, never as parts stitched together | Robert |
| Primarily for interfaces | Robert |
| Proportional, with widths in predictable ratios that realign often | Robert |
| Bold, italic, underline and similar must all work well | Robert |
| A fixed-width family, Pisar Fixed, in the same style | Robert, 2026-12-27 |
| 6-unit grid (`m` = 6). Finer 9- and 12-unit grids follow Franklin more closely but align less often | Default |
| Same widths across all four styles | Default |
| No kerning, because it would break alignment | Default |
| Italic is a 10° slant with unchanged letter shapes | Default |
| Square dots, and a slight slope on some small stems | Default |

## 4. Design specification

### 4.1 Metrics

All values are font units, 1000 per em. The source of truth is `sources/metrics.py`.

| Metric | Value |
|---|---|
| Grid unit | 150 |
| x-height / cap height / ascender / descender | 540 / 720 / 820 / −215 |
| Overshoot of round letters | 12 |
| Line box | 950 / −250 |
| Lowercase stem, regular / bold | 116 / 150 (21% / 28% of x-height) |
| Capital stem, regular / bold | 126 / about 161 |
| Italic angle | 10° |
| Underline position / thickness | −96 / 66 in every style |
| Strikethrough position / thickness | 330 / 60 regular, 80 bold |

### 4.2 Width grid

This is Pisar's grid. In Pisar Fixed, every character is 4 units wide.

| Units | Characters |
|---|---|
| 2 | space `!` `'` `,` `.` `:` `;` `i` `j` `l` `\|` `¦` `·` `‘` `’` `‹` `›` `¡` |
| 3 | `"` `(` `)` `-` `/` `I` `[` `\` `]` `grave` `f` `r` `t` `{` `}` `“` `”` `•` `°` `¹` `²` `³` `ª` `º` `¨` `¯` `´` `¸` |
| 4 | `#` `$` `*` `+` `0` `1` `2` `3` `4` `5` `6` `7` `8` `9` `<` `=` `>` `?` `E` `F` `J` `L` `P` `S` `T` `Z` `^` `_` `a` `b` `c` `d` `e` `g` `h` `k` `n` `o` `p` `q` `s` `u` `v` `x` `y` `z` `~` `–` `€` `£` `¥` `¢` `¤` `×` `÷` `±` `−` `¬` `≤` `≥` `≠` `µ` `§` `«` `»` `¿` `↑` `↓` `↕` `↖` `↗` `↘` `↙` |
| 5 | `&` `A` `B` `C` `D` `G` `H` `K` `N` `O` `Q` `R` `U` `V` `X` `Y` `¶` `✓` `✕` `✗` |
| 6 | `%` `@` `M` `W` `m` `w` `—` `…` `©` `®` `™` `←` `→` `↔` `¼` `½` `¾` |

An accented letter is as wide as its plain letter, except `ď`, `ľ` and `ŀ`. The extra letters and low quotes are:

| Units | Characters |
|---|---|
| 2 | `ı` `ȷ` `ł` `‚` |
| 3 | `ľ` `ŀ` `ŧ` `ſ` `„` |
| 4 | `ß` `ð` `þ` `ø` `đ` `ħ` `ŋ` `ĸ` `ĳ` `Þ` `Ł` `Ŀ` `Ŧ` |
| 5 | `ď` `Ð` `Đ` `Ø` `Ħ` `Ŋ` |
| 6 | `æ` `œ` `Æ` `Œ` `ŉ` |
| 7 | `Ĳ` |

`ď`, `ľ` and `ŀ` are one unit wider than `d` and `l`, because their mark sits beside the letter.

### 4.3 Drawing rules

1. **Slopes point one way.** The tops of `b d h k m n p r` slope 12°, high on the right. Other stems are square.
2. **Flat feet and tops only where they separate letters.** `d` and `q` have a foot on the right, `p` has one on both sides, and `b` has none. `i j l` have a flat top on the left.
3. **Dots are square,** except the oval inside `0` and the round `•`.
4. **Open shapes.** Keep the openings of `a c e s` wide.
5. **Two-story `a` and `g`.** Keep them in italic too.
6. **Softened corners.** Every corner is rounded slightly at build time. Inner joints are rounded more than outer corners.
7. **No visible seams.** If a join shows a step, notch or nub at 400 px, redraw it as one contour with `outline()`.

### 4.4 Capitals

One plain, sturdy set with square ends. `I` has bars and `J` has a top bar, which separates them from `l` and `1`. The Old English set and its automatic swapping were removed on 2026-12-29 and are in the git history up to `5a4c0cc`.

## 5. Requirements

P0 is needed for 1.0, P1 is wanted, P2 is later.

| ID | Requirement | Priority | Status | Done when |
|---|---|---|---|---|
| R1 | Widths are whole grid units and identical across styles | P0 | Done | Tests pass |
| R2 | Styles link as one family, and bold and italic are never faked | P0 | Tables done, apps untested | Each platform in R9 picks the right file |
| R3 | Underline and strikethrough are clear in every style | P0 | Checked in Chrome | Checked on each platform in R9 |
| R5 | Lookalike pairs meet the M1 targets | P0 | Met except `B8`, 0.1 over (K22) | See [M1](#8-roadmap) |
| R6 | No seams, specks or missing parts | P0 | Ongoing | Proof sheets reviewed by eye at 400 px |
| R7 | Western and Central European accents | P0 | Drawn, approved 2026-12-29 | See [M2](#8-roadmap) |
| R8 | Common interface symbols | P0 | Drawn, approved 2026-12-29 | See [M2](#8-roadmap) |
| R9 | Renders well on iOS, macOS, Windows, Android and the web | P0 | Chrome on Linux looked at earlier. Chromium and WebKit measured on one Mac, and Edge, Chrome and Firefox on Windows. None looked at by Robert yet. See [Platform checks](platform-checks.md) | Screenshots at 12, 14, 17 and 22 px approved |
| R10 | Survives user text settings: 200% zoom, larger Dynamic Type sizes and wider spacing | P0 | Bigger text and wider spacing measured on one Mac and on Windows. Zoom and Dynamic Type not tested | No clipping or collisions |
| R11 | Builds are reproducible from source | P0 | Done | Tests pass |
| R12 | Web files stay small | P1 | Done, 14 to 18 KB each | Under 40 KB per style after M2 |
| R13 | Pisar Fixed, the fixed-width family | P1 | Drawn in all four styles, approved 2026-12-30 | See [M5](#8-roadmap) |
| R15 | Font playground | P1 | Built, approved 2026-12-29 | See [Playground](#playground) |
| R14 | Variable font | P2 | Not started | Outlines don't match point for point today, so it needs a drawing plan first |

## 6. Architecture

```
sources/
  metrics.py      name, version and every family-wide number
  pen.py          drawing toolkit: strokes, polygons, contours, softening
  glyphs.py       lowercase, figures, punctuation; assembles the full set
  accents.py      accent marks, accented letters, æ œ ß ð þ and similar
  symbols.py      money, legal marks, math, arrows, check and cross
  small.py        superscripts, ordinals, fractions and the micro sign
  caps.py         capitals
  fixed.py        Pisar Fixed: shares, narrows or redraws the letters above
  styles.py       derives bold and italic
  build.py        writes fonts/ and svg/
tester/           specimen page for both families
playground/       page for comparing any fonts, and check/, the device check page
tools/            proof sheets, lookalike screen, page builder
tests/            automated checks and the glyph snapshot
reference/        comparison fonts, with their licenses
```

- **Python is the source of truth.** `fonts/`, `svg/`, `tester/index.html`, `playground/index.html` and `playground/check/index.html` are generated. Edits to an exported SVG are lost on the next build ([D4](#9-open-decisions)).
- **No runtime dependencies.** Python is only a build tool. Apps and sites ship font files.
- **Styles are derived.** A change to a regular glyph flows into all four styles, except for `0 8 %` (`BOLD` in `glyphs.py`), `¤ © ® ™ °` (`SYMBOLS_BOLD` in `symbols.py`) and `¹ ² ³ ª º ¼ ½ ¾` (`signs` in `small.py`). Those have their own bold drawings, so change both. Pisar Fixed has more bold drawings of its own, in `BOLD_REDRAWN` in `fixed.py`. The signs in `small.py` are made from full-size characters, so a change to `1 2 3 a o u` changes them too. The `4` in `¼ ¾` is drawn separately there, as `OPEN_FOUR`. A change to a letter it shares with Pisar changes both families. Accent marks set their regular and bold weights together in `accents.py`. Always check bold, where small gaps close up first.

## 7. Known issues

Similarity scores come from `tools/similarity.py`, and the table is for Pisar. 100 means identical under blur, and lower is better. Fixed issues are removed and their numbers are not reused.

| ID | Issue | Pisar | Franklin | Atkinson |
|---|---|---|---|---|
| K6 | `S` and `5` too alike, as in every font tested | 98.0 | 99.2 | 99.3 |
| K18 | `i` and `j` became more alike with square stems | 90.9 | 91.4 | 88.6 |
| | Average of 21 pairs | 93.8 | 95.5 | 94.8 |

- **K8. Uneven color.** `M` and `N` are lighter since M1 but still look a little darker than their neighbors, most of all in bold. `K` was listed too, but its ink is close to the average for capitals.
- **K10. Loose pairs.** Without kerning, "AV", "To" and "LT" show gaps. Any fix must move in whole units or be opt-in.
- **K11. No hinting.** The font asks for smooth, unhinted rendering. Systems that auto-hint can round letter widths at small sizes and break the equal-width promise, so check Windows, Linux and Android in M3. On 2026-12-30, Edge, Chrome and Firefox on a Windows machine at GitHub kept the widths of the seven characters measured exact, from 12 to 22 px, at 100% and 150% scale. Linux and Android are still to be measured, and nobody has looked at a real Windows screen.
- **K12. `I` and `l` are still close,** at 97.8 against 100.0 for Franklin and 98.4 for Atkinson. No target is set yet.
- **K14. `t` and `1` became more alike in M1,** from 96.8 to 98.0, because of the larger flag on `1`. Franklin scores 95.9 and Atkinson 96.7. The lookalike tool doesn't track this pair yet. **Accepted by Robert on 2026-12-27:** he compared three higher flags and prefers the current `1`, so don't redraw it for this.
- **K15. Bold `g` has a small flat corner inside its lower bowl.** It shows only at large sizes.
- **K16. `+` and `×` are nearly identical under blur,** at 99.3 against 98.5 for Franklin and 98.2 for Atkinson. Shrinking `×` barely helps, because both are crosses of the same weight. `÷` scores 98.8 against `+`, between Franklin at 98.6 and Atkinson at 99.8.
- **K17. Small unevenness in the symbols.** One stroke of `✕` is thicker than the other (112 and 92 units), which shows most in italic. The diagonal arrows sit 15 units off centre. In bold, vertical arrows are slightly thicker than horizontal ones (127 and 114 units). None of this shows at interface sizes.
- **K19. `0` and `8` are close under blur,** at 99.2 in both families, against 95.2 for Franklin and 97.1 for Atkinson. The lookalike tool doesn't track this pair yet.
- **K22. `B` and `8` just miss their target,** at 95.1 against 95. The more open `8` cost 1.0 point. Robert chose it on 2026-12-30 because the old top was narrow, most of all in bold.
- **K23. Edge and Chrome on Windows can trim the tallest accents,** by about half a pixel, when the line height is 1.2 and the box hides what sticks out. More line height should avoid it. Firefox doesn't do this.
- **K20. Bold capitals with slanted feet can touch in Pisar Fixed,** such as `KX`, `XX` and `AA`. In regular they stay apart.
- **K21. `Q` sits slightly low in both families.** Its top is 20 units below `O`.

## 8. Roadmap

### M1. Legibility fixes

**Done.** Robert approved these shapes on 2026-12-27. The calmer letters, drawn and approved on 2026-12-29, replaced them and still met every target. The more open `8` of 2026-12-30 puts `B8` just over its own (K22).

| Pair | Before | After | Target |
|---|---|---|---|
| `I1` | 98.4 | 96.6 | 96.9 |
| `l1` | 97.8 | 96.4 | 96.8 |
| `ao` | 98.1 | 96.7 | 96.8 |
| `O0` | 95.1 | 92.8 | 93 |
| `B8` | 96.4 | 94.9 | 95 |

The "After" scores are from 2026-12-27, for Regular. Bold has no targets of its own. It now meets all but `ao` (97.5) and `B8` (96.4).

None of the other 16 tracked pairs rose more than 0.3. Across all letters and figures, 240 pairs dropped by more than 0.3 and 111 rose, most of them pairs that were never close. The one that matters is `t1` (K14). Tight bold marks and rough joins were fixed, and `M` and `N` were lightened, though K8 remains in part.

### M2. Character set

**Done.** Everything below is drawn and approved.

- **Symbols first:** `… € £ ¥ ¢ © ® ™ ° × ÷ ± − ≤ ≥ ≠ § ¶ « » ‹ › ¡ ¿`, arrows, check and cross. Drawn on 2026-12-27 and approved by Robert on 2026-12-29. Money is as wide as a figure, `…` is exactly three periods, and arrows stay upright in italic so they still point the right way. `✕` and `✗` share one drawing.
- **Accents:** Latin-1, Latin Extended-A and the Romanian `Ș ș Ț ț`. Drawn and approved on 2026-12-29. Each mark is drawn once in `accents.py` and placed on the finished letter, so one change updates every form.
- **Line box:** unchanged at 950 / −250. Every accent fits. Stacked accents, as in Vietnamese, would not, and they are outside this set.
- `Ģ Ķ ķ Ļ ļ Ņ ņ Ŗ ŗ Ș ș Ț ț` have a comma below, and `ģ` has one above. `Ç ç Ş ş Ţ ţ` have a cedilla.
- The mark beside `ď ľ Ľ ť` is slimmer than an apostrophe and leans, so `ď` doesn't read as `d'`. FontBakery can't measure it and asks for a check by eye (`decomposed-outline`), which is expected.
- **Last Latin-1 signs:** `¤ ¦ ¨ ª ¬ ¯ ² ³ ´ µ ¸ ¹ º ¼ ½ ¾`. Drawn and approved on 2026-12-30. `ª º` are underlined, so `º` can't be taken for `°`, and `µ` has a long left leg to set it apart from `u`. In Pisar Fixed, `¼ ½ ¾` are cramped at small sizes.

### M3. Platform checks

**In progress.** The steps and results are in [Platform checks](platform-checks.md), and the device check page is `playground/check/`.

- iOS and macOS sample screens, plus Safari, Chrome, Firefox, Windows and Android.
- Dynamic Type, Bold Text, zoom to 200%, dark mode, high contrast.
- Decide on hinting from the Windows results.

### M4. Testing with low-vision readers

See [section 10](#10-validation-plan). This has to happen before any public claim about accessibility.

### M5. Pisar Fixed

A separate family in the same style, with every character 4 units (600) wide in all four styles. `sources/fixed.py` builds it from the current letters:

- Characters that are already 4 units are shared with Pisar unchanged, except `0 8 – ĳ`. Narrow marks are centered.
- Most wide letters and symbols are redrawn with the same pen, so strokes stay even. `™ ¶ ✓ ď` are squeezed instead. `f i j l r t I` are redrawn wider, to fill the space.
- Narrowing `O` and `B` brought them close to the figures, so all four are redrawn. `O` is squarer and `B` fuller. `0` is narrower, and slightly thin at top and bottom. `8` has a wide foot and an open top. A smaller top scored better against `B` and `9`, but Robert found it hard to read (2026-12-30).
- `i` has a flat top and no foot. A foot made it more like `1` and `I`. In [a 2010 study](https://doi.org/10.1075/idj.18.2.03bei) of people with typical sight, `i` with only a top slab was easier to identify from a distance than `i` with slabs at top and foot, but the difference was reliable in only one of two fonts, and it did not hold for letters shown very briefly. Without the foot, `i` scores slightly closer to `l` and `t`.

Robert approved the shapes on 2026-12-30. The tests hold them to their own glyph snapshot and lookalike scores, and the specimen page and playground include them. Add box-drawing characters only if Robert wants it for terminals.

### M6. Release

A downloadable package. The awrylabs.com page is already live.

### Playground

Robert asked on 2026-12-29 for an interactive page for testing, comparing and learning about fonts, themed around old typewriters. It is `playground/index.html`, built from `template.html` by `tools/build_tester.py`.

- **Compare:** up to four sheets, each with its own font and spacing. All show the same text, and typing on any of them changes it (Robert, 2026-12-29). Pisar, Pisar Fixed, Libre Franklin and Atkinson Hyperlegible Next are included. Other fonts come from the visitor's computer, or from a file they open, which never leaves it.
- **Lookalikes:** the method of `tools/similarity.py` in the browser. Scores differ by up to about half a point because it works at a lower resolution.
- **What a computer sees:** Tesseract.js 7.0.0, loaded only when someone presses a button, about 5 MB. Robert decided on 2026-12-29 to keep our own copy in `playground/tesseract/`, so the page loads nothing from any other site. The test doesn't run on a page opened from disk, because browsers block it there. It is framed as a test of computers, never of people, and names some of the fonts Tesseract was trained on.
- **Catch the letter:** a game Robert approved on 2026-12-30, and changed the same day after playing it. A letter shows for 0.2, 0.1 or 0.05 seconds, then random strokes cover it. It uses the fonts on the sheets at matching x-heights. The player picks 12 to 60 turns, shared equally between the fonts. Each game picks 16 answer keys at random from 48, in sets of four that look alike, and half of them always come from the hardest sets, such as `I l 1 i`. The letters shown are drawn from those keys. Every font gets the same letters, in mixed order, so in short games with several fonts a careful player can guess what is still to come. Font names stay hidden until the end. After each answer the game says what the letter was and shows it. Replay flashes it again, before or after answering. An answer given after a replay is counted separately, so only first looks score. The answer keys use the device's own font, so they don't help a font being tested. It always uses regular, because not every font has a real bold or italic. A letter that stayed up too long is shown once more later, then left out of the score, and the results say so. Scores are kept in the browser and never sent, so we learn from them only if someone shares theirs. It is a game, not evidence about readers. The page says what else affects a score.
- **A small book of letters:** the history lessons, one spread at a time, with scans of real pages (Robert, 2026-12-30). A lesson goes in the booklet when it has a picture. `playground/booklet/README.md` gives each picture's source and why we can use it.
- **Lessons:** every claim about research or history links to its source. Check the source before changing one.
- **Theme:** the typewriter stays around the samples. The page around it follows the project page, awrylabs.com/pisar.html: its colors, paper texture, and inked section headings, all copied in so nothing loads from another site. Its header and footer follow the other awryLabs apps: the name, an awryLabs link, and three links at the foot. `paper.webp` is our own work. The page stays off-white in dark mode, as the project page does. The worn ribbon is an effect that starts off.
- **Address:** pisar.awrylabs.com, chosen by Robert on 2026-12-29 and live since then. `.github/workflows/publish.yml` runs the tests on every push to `main`, then publishes `playground/` without the templates. The [privacy page](https://awrylabs.com/pisar/privacy/) says what the page saves and contacts, so it has to change if either does.
- **Pictures:** `tools/proof.py` draws `icon.png`. `share.png`, shown when someone shares a link, is a 1200 by 630 screenshot of the page with its awryLabs link and controls hidden and the title changed to "Pisar font playground". Replace it by hand if the page's look changes.

## 9. Open decisions

These are Robert's. Don't settle them by default. D1, D2 and D3 are decided and kept here for the record.

| ID | Question | Recommendation |
|---|---|---|
| D1 | Final name | **Decided 2026-12-27: Pisar**, a Slavic word for "scribe". No existing font of that name was found in a font-name database or a web search |
| D2 | Keep the thorn on capital stems? | **Decided 2026-12-29: no.** Robert chose plain capitals |
| D3 | License | **Decided 2026-12-27: SIL Open Font License 1.1.** Anyone can use, embed and modify the font, but not sell it on its own. The text is in `OFL.txt` |
| D4 | Will letters be edited in a drawing app? | Stay with Python source for now. If Robert wants to edit by hand, an SVG import step has to be added first |
| D5 | Is a small-size version worth the extra files? | Decide after M3 screenshots |

## 10. Validation plan

1. **Every change:** automated tests, then proof sheets reviewed by eye.
2. **Every milestone:** lookalike screen against the two reference fonts.
3. **M4, with readers:**
   - Recruit people with varied conditions, including central and side vision loss. Blur imitates neither.
   - Compare with Atkinson Hyperlegible Next, Libre Franklin and a Courier-style font, matched by x-height and stroke weight.
   - Measure letter confusions, smallest readable size and reading speed. Record preference separately.
   - Randomize font order, keep font names hidden, and set the sample size and success criteria in advance.

## 11. Evidence and its limits

- **Purpose-built fonts help modestly.** In 19 readers with macular degeneration, two fonts designed for them allowed smaller print than Helvetica or Times, but neither beat Courier [1].
- **Letter tops matter in words.** Removing the upper half of words hurts reading more than removing the lower half. Earlier work found no such advantage for isolated letters [2].
- **Fixed width can help near the limit of vision.** Courier could be read at smaller sizes than Times. At top speed, readers with typical sight were 5% faster with Times, but readers with low vision were 10% slower [3]. A later review calls font effects small overall [4].
- **Evidence on weight is mixed.** One thesis links stroke widths of 22–33% of x-height to better legibility in low vision [5]. A study of central vision loss found no gain in reading speed from strokes bolder than standard [6]. Regular sits just under that range at 21%, and bold is inside it.
- **Alignment is a design choice.** No evidence was found that it improves reading.
- **The blur screen is not evidence of readability.** It only catches regressions.

## 12. Using the font

**Web**

```css
@font-face {
  font-family: "Pisar";
  src: url("Pisar-Regular.woff2") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}
/* repeat for Bold (700), Italic (400 italic) and BoldItalic (700 italic).
   For Pisar Fixed, use the PisarFixed files and font-family: "Pisar Fixed", monospace */
body {
  font-family: "Pisar", sans-serif;
  font-synthesis: none; /* never fake a style */
}
```

Letter spacing keeps the grid only if it is the same everywhere.

**iOS and macOS (SwiftUI)**

Add the TTF files to the target and list them under `UIAppFonts` on iOS, or `ATSApplicationFontsPath` on macOS.

```swift
Text("Save Changes")
    .font(.custom("Pisar-Regular", size: 17, relativeTo: .body)) // scales with Dynamic Type
```

Custom fonts may not respond to the Bold Text setting by themselves. Read `legibilityWeight` from the environment and switch to `Pisar-Bold`. The matching widths mean nothing will reflow.

## 13. References

1. Xiong, Lorsung, Mansfield, Bigelow and Legge (2018). Fonts Designed for Macular Degeneration: Impact on Reading. *IOVS* 59(10). <https://pmc.ncbi.nlm.nih.gov/articles/PMC6100668>
2. Study of upper and lower word halves in reading, *Psychonomic Bulletin & Review*. <https://doi.org/10.3758/s13423-012-0304-0>
3. Mansfield, Legge and Bane (1996). Psychophysics of Reading XV: Font Effects in Normal and Low Vision. *IOVS* 37(8). [PDF](https://legge.dl8.umn.edu/sites/legge.psych.umn.edu/files/files/media/mansfield96_psychophysics_of_reading_xv-_font_effects_in_normal_and_low_vision.pdf)
4. Legge (2016). Reading Digital with Low Vision. *Visible Language* 50.2. [PDF](https://legge.dl8.umn.edu/sites/legge.psych.umn.edu/files/2020-08/Legge%202016%20Reading%20with%20Digital%20Low%20Vision.pdf)
5. von Ompteda. The Influence of Stroke Width on Legibility for Low Vision Adults. PhD thesis, Royal College of Art. [PDF](https://researchonline.rca.ac.uk/5084/1/PhD%20von%20Ompteda%20-%20RCA%20Repository.pdf)
6. Study of stroke-width boldness and reading speed in central vision loss. <https://pmc.ncbi.nlm.nih.gov/articles/PMC6287928>
