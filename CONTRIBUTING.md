# Contributing to Pisar

Thank you for helping. The most useful things you can send are:

- **Letters you confuse.** Say which ones, at what size, on what device, and add a picture if you can.
- **Rendering problems,** such as uneven letters or widths in one browser or system.
- **Missing characters** for a language written in Latin letters.
- **Fixes** to the scripts, tests, playground or documentation.

[Open an issue](https://github.com/rhoekstr/pisar/issues) for any of these. The overall style is settled, so changes to it (new decoration, other capitals, a different build) won't be accepted. The [design document](docs/PRD.md) explains what has been decided and why.

## Open an issue first

Please ask before you:

- change a letter's width or the line height, or add kerning
- redraw a letter that already works
- settle anything listed under [open decisions](docs/PRD.md#9-open-decisions)
- add a dependency

Small fixes can go straight to a pull request.

## Set up

You need Python 3.12 to 3.14.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
```

On Windows, activate with `.venv\Scripts\activate`.

| Command | What it does |
|---|---|
| `python sources/build.py` | Builds `fonts/` and `svg/` |
| `python tools/build_tester.py` | Builds `tester/index.html` and `playground/index.html` |
| `python tools/proof.py` | Draws the proof sheets in `docs/images/` |
| `python tools/proof.py "Some text"` | Draws your own text in all four styles |
| `python -m pytest` | Runs the tests |
| `python tools/similarity.py` | Scores how alike letters look, beside two other fonts |
| `fontbakery check-universal fonts/ttf/*.ttf` | Checks the font files |

## Rules

- Don't edit `fonts/`, `svg/`, `tester/index.html` or `playground/index.html` by hand. They are generated.
- Every width is a whole number of grid units and is the same in all four styles.
- Don't copy outlines from another font, including the ones in `reference/`.
- Don't describe the font as proven to help people with low vision. It hasn't been tested with any.
- The playground must not load anything from another site.

## Changing a letter

1. Edit it in `sources/`. For a shape that must read as one piece, use `outline()` with a single contour instead of joining parts.
2. Build the fonts, then the pages, then run the tests. The snapshot test fails on purpose when a shape changes.
3. **Look at it** at about 400 px in all four styles. Numbers miss things: one edit deleted the upper half of the curly braces, and only a look at the page caught it.
4. Check bold most carefully. It is made by growing the outline, so narrow gaps close and thin tips turn into nubs.
5. When it looks right, accept the new shape with `UPDATE_SNAPSHOT=1 python -m pytest`. In PowerShell, run `$env:UPDATE_SNAPSHOT=1` first, then `python -m pytest`, then `Remove-Item Env:UPDATE_SNAPSHOT`.
6. If the lookalike scores changed, save them with `python tools/similarity.py --save`.
7. Draw the proof sheets again, and add a line to `CHANGELOG.md`.

The published fonts are built on a Mac. Other systems may round some points differently, so if the test that compares fonts with their sources fails for you, say so in the pull request.

## Pull requests

A good one:

- does one thing, and says why
- shows before and after pictures in all four styles, if a letter changed
- passes the tests (run them yourself, because they don't run on pull requests yet)
- has a line in `CHANGELOG.md`

FontBakery should report only these:

- a warning about missing kerning, which is intended
- a request to check `ď ľ Ľ ť` by eye (`decomposed-outline`)
- an error on `fontdata_namecheck`, only when that site can't be reached

## License

Pisar is under the [SIL Open Font License 1.1](OFL.txt). By contributing, you agree to release your work under the same license.
