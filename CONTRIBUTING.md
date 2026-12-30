# Contributing to Pisar

Thank you for helping. The most useful things you can send are:

- **Letters you confuse.** Say which ones, at what size, on what device, and add a picture if you can.
- **Rendering problems,** such as uneven letters or widths in one browser or system. The [device check page](https://pisar.awrylabs.com/check/) collects the details for you.
- **Missing characters** for a language written in Latin letters.
- **Fixes** to the scripts, tests, playground or documentation.

Report problems and requests as [issues](https://github.com/rhoekstr/pisar/issues). Small fixes can go straight to a pull request. The overall style is settled, so changes to it (new decoration, other capitals, a different build) won't be accepted. The [design document](docs/PRD.md) explains what has been decided and why.

## Open an issue first

Please ask before you:

- change a letter's width or the line height, or add kerning
- redraw a letter that already works
- settle anything listed under [open decisions](docs/PRD.md#9-open-decisions)
- add a dependency

## Set up

You need Python 3.12 to 3.14. Fork the repository, then run these in a clone of your fork:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
```

On Windows, use `python` instead of `python3`, and activate with `.venv\Scripts\activate`.

| Command | What it does |
|---|---|
| `python sources/build.py` | Builds `fonts/` and `svg/` |
| `python tools/build_tester.py` | Builds `tester/index.html`, `playground/index.html` and `playground/check/index.html` |
| `python tools/proof.py` | Draws the proof sheets and the README's pictures in `docs/images/`, and the playground's icon |
| `python tools/proof.py "Some text"` | Draws your own text in all four styles, in `docs/images/custom.png` and, for Pisar Fixed, `custom-fixed.png` |
| `python -m pytest` | Runs the tests |
| `python tools/similarity.py` | Scores how alike letters look, beside two other fonts |
| `fontbakery check-universal fonts/ttf/Pisar-*.ttf` | Checks Pisar's font files. Run it again with `PisarFixed-*.ttf` |

## Rules

- Don't edit `fonts/`, `svg/`, `tester/index.html`, `playground/index.html` or `playground/check/index.html` by hand. They are generated.
- Every width is a whole number of grid units and is the same in all four styles. In Pisar Fixed, every character is 4 units wide.
- Don't copy outlines from another font, including the ones in `reference/`.
- Don't describe the font as proven to help people with low vision. It hasn't been tested with any.
- The playground must not load anything from another site.

## Changing a letter

1. Run `python tools/proof.py "Your letters"` and keep copies of the two pictures it makes as the "before". The next run overwrites them, and git ignores them.
2. Edit the letter in `sources/`. For a shape that must read as one piece, use `outline()` with a single contour instead of joining parts. `0 8 % ¤ © ® ™ °` and `¹ ² ³ ª º ¼ ½ ¾` (in `sources/small.py`) have their own bold drawings, so change those too. Pisar Fixed redraws some letters in `sources/fixed.py` and takes the rest from Pisar, so check both families. Its own bold drawings are in `BOLD_REDRAWN` there.
3. Build the fonts, then the pages, then run the tests. Two of them can fail because of your change:
   - **Snapshot:** a letter's width, edges or number of outlines changed. This is expected. It doesn't notice smaller changes, so a pass doesn't mean nothing moved.
   - **Lookalikes:** two letters became more alike. Try to redraw before accepting it.
4. **Look at it.** Open `tester/index.html`, zoom in until the letter is about 400 px tall, and check all four styles, then again with Fixed width on. Numbers miss things: one edit deleted the upper half of the curly braces, and only a look at the page caught it.
5. Check bold most carefully. Most bold letters are made by growing the outline, so narrow gaps close and thin tips turn into nubs.
6. When it looks right, accept the new shape with `UPDATE_SNAPSHOT=1 python -m pytest`. In PowerShell, run `$env:UPDATE_SNAPSHOT=1` first, then `python -m pytest`, then `Remove-Item Env:UPDATE_SNAPSHOT`.
7. If the lookalike scores changed, save them with `python tools/similarity.py --save`. If a pair became more alike, say so in the pull request, because saving stops the test from flagging it.
8. Draw the proof sheets again.

The published fonts are built on a Mac. Other systems may round some points differently, so if the test that compares fonts with their sources fails for you, say so in the pull request.

## Pull requests

A good one:

- does one thing, and says why
- shows before and after pictures in all four styles of each family it affects, if a letter changed
- passes the tests (run them yourself, because they don't run on pull requests yet)
- has a line in `CHANGELOG.md`

Run FontBakery on one family at a time, because it reports two together as a naming error. It should report only these:

- a warning about missing kerning in Pisar, which is intended
- a warning that `numberOfHMetrics` is 1 in Pisar Fixed, because fontTools stores a width shared by every character only once
- a request to check `ď ľ Ľ ť` by eye (`decomposed-outline`)
- an error on `fontdata_namecheck`, only when that site can't be reached

## License

Pisar is under the [SIL Open Font License 1.1](OFL.txt). By contributing, you agree to release your work under the same license.
