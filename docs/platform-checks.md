# Platform checks

How to check Pisar and Pisar Fixed on real devices, and what we have found. This is milestone M3 in the [design document](PRD.md#8-roadmap).

## Check a device

1. Open the [device check page](https://pisar.awrylabs.com/check/) in the browser you want to test. It takes about five minutes and sends nothing.
2. Fill in your device and system version, then answer the seven questions (six on a computer).
3. Take screenshots of section 1, as many as it needs. Don't zoom in first.
4. Press **Copy results**, and paste them with the screenshots into a [new GitHub issue](https://github.com/rhoekstr/pisar/issues/new). You need a free account, and issues are public.

Do this once with your normal settings. If you have time, change one setting from the table, reload the page and do it again. Send each set of results, and say which setting you changed.

| Platform | Browser | Settings to try, and where they usually are |
|---|---|---|
| Windows | Edge, Chrome and Firefox | 100% and 150% scale (System > Display), and a contrast theme (Accessibility > Contrast themes) |
| Android | Chrome | Largest font size, and bold text (Accessibility or Display, depending on the phone) |
| iPhone or iPad | Safari | Larger Text, Bold Text and Increase Contrast (Accessibility > Display & Text Size) |
| Mac | Safari, Chrome and Firefox | Increase Contrast (Accessibility > Display), and an outside monitor if you have one |
| Linux | Chrome and Firefox | 100% display scaling |

On each platform, also try dark mode once and zoom the browser to 200% once.

Windows matters most. The fonts have no hinting, so an ordinary Windows screen at 100% scale is where rounded widths or blotchy letters are most likely.

## Check the installed fonts

The page uses web fonts. Apps use installed ones, so do this once each on Windows and Mac:

1. Install the eight files in `fonts/ttf`.
2. Open a word processor. The font menu should list **Pisar** and **Pisar Fixed**, once each or with their four styles.
3. Type `Million 1808` on four lines. Use the app's **B** and **I** buttons to make the second bold, the third italic and the fourth both. All four should be equally wide.
4. Underline and strike through part of each line. The lines should be even and in the right place.
5. Equal widths don't prove that bold and italic are real, because an app can fake both at the same width. Save the page as a PDF and look at its list of fonts, which Adobe Reader shows under Properties > Fonts. It should name Pisar-Bold, Pisar-Italic and Pisar-BoldItalic. Nobody has tried this step yet, so tell us if it doesn't work.
6. Post the app's name and what you saw as a GitHub issue.

## Results

"Measured" means the page's own checks passed. "Looked at" means a person answered the questions.

| Date | Device | Browser | Measured | Looked at | Notes |
|---|---|---|---|---|---|
| 2026-12-30 | Mac | Chromium 156 | Passed | Not yet | |
| 2026-12-30 | Mac | WebKit, the engine in Safari | Passed | Not yet | Not Safari itself |

No installed fonts have been checked yet.

## What the results decide

- **Hinting:** add it only if Windows rounds widths or draws small sizes badly.
- **A small-size version:** decide from the 12 and 14 px screenshots.
- **Done when** R2, R3, R9 and R10 in the [design document](PRD.md#5-requirements) are met, including Robert's approval of screenshots at 12, 14, 17 and 22 px.

Still to do: sample screens built as real iPhone, Mac and Android apps. They are the only way to check how apps handle Dynamic Type and Bold Text.

## Changing the page

Edit `playground/check/template.html`, not `index.html`. [Set up](../CONTRIBUTING.md#set-up) the project, run `python tools/build_tester.py`, and open `playground/check/index.html`.
