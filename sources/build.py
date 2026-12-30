"""Build every style: python sources/build.py

Writes fonts/ttf, fonts/webfonts (WOFF2) and svg/<style>/. Those folders are generated, so
never edit them by hand.
"""

import calendar
import math
import shutil
import time
import unicodedata
from pathlib import Path

from fontTools.agl import UV2AGL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.otlLib.builder import buildStatTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import ttProgram

import metrics as M
from accents import compose
from glyphs import BOLD, G, RECIPES
from pen import join, soften
from styles import embolden, remap, slant
from symbols import ARROWS

ROOT = Path(__file__).resolve().parent.parent
STYLES = {"Regular": (False, False), "Bold": (True, False), "Italic": (False, True), "Bold Italic": (True, True)}
SMALL_MARKS = ".,:;\u00b7\u2022"  # softened less, or their points disappear
ELLIPSIS = "…"  # set as three periods, so it matches "..." exactly


def glyph_name(key):
    char, dot, form = key.partition(".plain")
    return UV2AGL.get(ord(char), f"uni{ord(char):04X}") + dot + form


# calt: two or more capitals in a row become plain. ss01: plain capitals everywhere.
CAPITALS = sorted(key for key in G if key + ".plain" in G)
FEATURES = f"""
languagesystem DFLT dflt; languagesystem latn dflt;
@old = [{' '.join(map(glyph_name, CAPITALS))}];
@plain = [{' '.join(glyph_name(c + '.plain') for c in CAPITALS)}];
lookup toPlain {{ sub @old by @plain; }} toPlain;
feature calt {{
  sub @old' lookup toPlain @old;
  sub @plain @old' lookup toPlain;
}} calt;
feature ss01 {{ featureNames {{ name "Plain capitals"; }}; sub @old by @plain; }} ss01;
"""


def svg_name(key):
    """Safe on case-insensitive disks such as the macOS default."""
    name = glyph_name(key)
    return name + "-cap" if len(key) == 1 and key.isupper() else name


def weigh(key, bold):
    """The unsoftened drawing in regular or bold."""
    path = G[key][1]
    return embolden(BOLD.get(key, path), key) if bold else path


def draw(key, bold, italic):
    width, path = G[key]
    if key == ELLIPSIS:
        step, period = draw(".", bold, italic)
        return width, join(*(remap(period, lambda x, y, dx=i * step: (x + dx, y)) for i in range(3)))
    if key in RECIPES:
        path = compose(RECIPES[key], lambda base: weigh(base, bold), lambda base: G[base][0], bold)
    elif path is None:
        return width, None
    else:
        path = weigh(key, bold)
    path = soften(path, 5, 8) if key in SMALL_MARKS else soften(path)
    if italic and key not in ARROWS:  # a slanted arrow would point somewhere else
        path = slant(path)
    path.simplify(fix_winding=True, clockwise=True)
    return width, path


def notdef():
    pen = TTGlyphPen(None)
    for x0, y0, x1, y1, step in ((60, 0, 540, 720, 1), (130, 70, 470, 650, -1)):
        pts = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)][::step]
        pen.moveTo(pts[0])
        for p in pts[1:]:
            pen.lineTo(p)
        pen.closePath()
    return pen.glyph()


def add_tables(font, bold, italic):
    """Unhinted rendering settings, plus the STAT table that tells apps how the styles relate."""
    gasp = newTable("gasp")
    gasp.version, gasp.gaspRange = 1, {0xFFFF: 0x0F}
    font["gasp"] = gasp
    prep = newTable("prep")
    prep.program = ttProgram.Program()
    prep.program.fromAssembly(["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"])
    font["prep"] = prep
    weight = dict(value=700, name="Bold") if bold else dict(value=400, name="Regular", flags=2, linkedValue=700)
    slope = dict(value=1, name="Italic") if italic else dict(value=0, name="Roman", flags=2, linkedValue=1)
    axes = [dict(tag="wght", name="Weight", values=[weight]), dict(tag="ital", name="Italic", values=[slope])]
    buildStatTable(font, axes, macNames=False)


def write_svg(folder, key, width, path):
    pen = SVGPathPen(None, ntos=lambda v: f"{round(v, 1):g}")
    path.draw(TransformPen(pen, (1, 0, 0, -1, 0, 820)))
    title = unicodedata.name(key[0]).lower() + (" (plain)" if len(key) > 1 else "")
    (folder / f"{svg_name(key)}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 1060">'
        f'<title>{title}</title><path d="{pen.getCommands()}"/></svg>\n'
    )


def build(style, out=ROOT):
    bold, italic = STYLES[style]
    file = f"{M.FAMILY}-{style}".replace(" ", "")
    svg = out / "svg" / style.replace(" ", "-").lower()
    for folder in (out / "fonts/ttf", out / "fonts/webfonts", svg):
        folder.mkdir(parents=True, exist_ok=True)

    order, cmap, glyphs, widths = [".notdef"], {}, {".notdef": notdef()}, {".notdef": 4 * M.U}
    for key in sorted(G):
        width, path = draw(key, bold, italic)
        name = glyph_name(key)
        order.append(name)
        widths[name] = width
        if len(key) == 1:
            cmap[ord(key)] = name
        pen = TTGlyphPen(None)
        if path is not None:
            path.draw(Cu2QuPen(pen, 0.6))
            write_svg(svg, key, width, path)
        glyphs[name] = pen.glyph()
    cmap[0xA0] = "space"

    fb = FontBuilder(M.UPM, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    glyf = fb.font["glyf"]
    fb.setupHorizontalMetrics({n: (widths[n], getattr(glyf[n], "xMin", 0) or 0) for n in order})
    fb.setupHorizontalHeader(
        ascent=M.LINE_TOP,
        descent=M.LINE_BOTTOM,
        caretSlopeRise=1000 if italic else 1,
        caretSlopeRun=round(1000 * math.tan(math.radians(M.ITALIC_ANGLE))) if italic else 0,
    )
    fb.setupNameTable(
        dict(
            familyName=M.FAMILY,
            styleName=style,
            uniqueFontIdentifier=f"{M.FAMILY} {style} {M.VERSION}",
            fullName=f"{M.FAMILY} {style}",
            psName=file,
            version=f"Version {M.VERSION}",
            copyright=M.COPYRIGHT,
            licenseDescription=M.LICENSE,
            licenseInfoURL=M.LICENSE_URL,
        ),
        mac=False,
    )
    fb.setupOS2(
        version=4,
        fsType=0,  # installable embedding, as the OFL allows
        sTypoAscender=M.LINE_TOP,
        sTypoDescender=M.LINE_BOTTOM,
        sTypoLineGap=0,
        usWinAscent=M.LINE_TOP,
        usWinDescent=-M.LINE_BOTTOM,
        sxHeight=M.XH,
        sCapHeight=M.CAP,
        usWeightClass=700 if bold else 400,
        # USE_TYPO_METRICS, then BOLD, ITALIC or REGULAR
        fsSelection=0x80 | (0x20 if bold else 0) | (0x01 if italic else 0) | (0 if bold or italic else 0x40),
        yStrikeoutPosition=M.STRIKE_Y,
        yStrikeoutSize=M.STRIKE_SIZE[bold],
        ySuperscriptXSize=650,
        ySuperscriptYSize=650,
        ySuperscriptYOffset=350,
        ySubscriptXSize=650,
        ySubscriptYSize=650,
        ySubscriptYOffset=120,
        ulCodePageRange1=1,  # Latin 1
        ulCodePageRange2=0,
    )
    fb.setupPost(
        italicAngle=-M.ITALIC_ANGLE if italic else 0,
        underlinePosition=M.UNDERLINE_Y,
        underlineThickness=M.UNDERLINE_SIZE,
    )
    fb.setupMaxp()
    font = fb.font
    font["head"].macStyle = (1 if bold else 0) | (2 if italic else 0)
    font["head"].fontRevision = float(M.VERSION)
    font["head"].created = font["head"].modified = calendar.timegm(time.strptime(M.RELEASED, "%Y-%m-%d")) + 2082844800
    font.recalcTimestamp = False
    addOpenTypeFeaturesFromString(font, FEATURES)
    add_tables(font, bold, italic)
    ttf = out / "fonts/ttf" / f"{file}.ttf"
    font.save(ttf)
    web = TTFont(ttf, recalcTimestamp=False)
    web.flavor = "woff2"
    web.save(out / "fonts/webfonts" / f"{file}.woff2")
    print(f"{style}: {len(order)} glyphs")
    return ttf


def main():
    for folder in ("fonts/ttf", "fonts/webfonts", "svg"):
        shutil.rmtree(ROOT / folder, ignore_errors=True)
    for style in STYLES:
        build(style)


if __name__ == "__main__":
    main()
