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

## Check Windows without a Windows computer

GitHub can open the page in Edge, Chrome and Firefox on one of its own Windows machines, at 100% and 150% scale, set in the browser rather than in Windows. Anyone who can write to the repository can start it, or you can run it in your own fork:

```bash
gh workflow run windows.yml
```

Or open the Actions tab, choose **Check Windows**, and press **Run workflow**. When it finishes, the run's page has a `windows-screenshots` download with a full-page picture and the measurements for each browser and scale. It doesn't change the site. The run fails if the page reports a problem, and the pictures are kept for 90 days.

These pictures show what the browser drew, not how it looks on a real screen, so they don't replace a person with a Windows computer. Firefox leaves out the colored edges of ClearType, the way Windows smooths text, in its screenshots.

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
| 2026-12-30 | GitHub's Windows machine, 100% and 150% scale | Edge 159, Chrome 159, Firefox 162 | Passed | Not yet | Windows Server, not Windows 11. Screenshots only |

No installed fonts have been checked yet.

### What the Windows pictures show

Claude looked at these closely. No person has yet.

- **Good:** nothing is broken or missing from 12 px up. Weight looks even, `rn` stays apart from `m`, columns line up, and lines sit where they should. At 150% every size is clean.
- **Soft at 100%:** the tops of capitals and figures turn gray at 12 px, and the tops of lowercase letters at 14 px. Windows' own fonts are crisper here, because they are hinted.
- **Crowded at 100%, in Pisar Fixed:** bold `m` at 12 and 14 px, the dot in `0` at 12 px, and `¼ ½ ¾` at 17 px. Hinting would not fix these.
- **Trimmed accents:** in Edge and Chrome, the tops of `Å Š Ő` lose about half a pixel when the line height is 1.2 and the box hides what sticks out.

## What the results decide

- **Hinting:** add it only if Windows rounds widths or draws small sizes badly. The first pictures don't show a need. Decide after someone looks at 12 and 14 px on an ordinary Windows screen at 100%.
- **A small-size version:** decide from the 12 and 14 px screenshots.
- **Done when** R2, R3, R9 and R10 in the [design document](PRD.md#5-requirements) are met, including Robert's approval of screenshots at 12, 14, 17 and 22 px.

Still to do: sample screens built as real iPhone, Mac and Android apps. They are the only way to check how apps handle Dynamic Type and Bold Text.

## Changing the page

Edit `playground/check/template.html`, not `index.html`. [Set up](../CONTRIBUTING.md#set-up) the project, run `python tools/build_tester.py`, and open `playground/check/index.html`.
