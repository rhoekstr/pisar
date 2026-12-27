# Pisar

An original interface typeface: Franklin Gothic build, Old English capitals, letter widths on a grid. Read `docs/PRD.md` before changing any design. It records what Robert has decided and what is still open.

## Commands

```bash
python3 -m venv .venv && source .venv/bin/activate   # Python 3.12 to 3.14
pip install -r requirements-dev.txt

python sources/build.py          # fonts/ and svg/
python -m pytest                 # run after every build
python tools/proof.py            # proof sheets in docs/images/
python tools/proof.py "Some text"  # your own text in all four styles
python tools/similarity.py       # lookalike scores against two other fonts
python tools/build_tester.py     # tester/index.html
fontbakery check-universal fonts/ttf/*.ttf
```

On Windows, activate with `.venv\Scripts\activate`, and in PowerShell set `$env:UPDATE_SNAPSHOT=1` before running pytest instead of putting it on the same line.

## Rules

- Never edit `fonts/`, `svg/` or `tester/index.html`. They are generated.
- Every width is a whole number of grid units and is the same in all four styles.
- Don't add kerning, change widths or change the line box without asking Robert.
- Open decisions (PRD section 9) are Robert's. Ask, don't pick.
- Never describe the font as proven to help low-vision readers. It hasn't been tested with any.
- Don't copy outlines from another font, including the ones in `reference/`.
- Keep dependencies to what is in `requirements.txt` unless there is a strong reason.

## Changing a letter

1. Edit it in `sources/`. For a shape that must read as one piece, use `outline()` with a single contour instead of joining parts.
2. Build, then run the tests. The snapshot test fails on purpose when a shape changes.
3. **Look at it** at about 400 px in all four styles. Numbers miss things: one edit deleted the upper half of the curly braces and nothing but a look at the page caught it.
4. Check bold most carefully. It is derived by growing the outline, so narrow gaps close and thin tips turn into nubs.
5. When it looks right, run `UPDATE_SNAPSHOT=1 python -m pytest`, and `python tools/similarity.py --save` if scores changed.
6. Rebuild the proofs and tester. Add a line to `CHANGELOG.md`.

## Before every push

Run a multi-agent review covering:

- errors and robustness
- clear, current documentation
- concise code
- a visual check of the proof sheets and tester for alignment problems and visual inconsistencies

## FontBakery: expected results

- Warning about missing kerning: intended.
- Error on `fontdata_namecheck`: only when the site can't be reached. If it does connect, it should find no other font called Pisar.
- Anything else is new. Fix it.
