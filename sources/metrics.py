"""Family-wide constants. Change a vertical metric here and every glyph follows."""

FAMILY = "Pisar"
VERSION = "0.200"
COPYRIGHT = "Copyright 2026 Awry Labs (https://github.com/rhoekstr/pisar)"
LICENSE = "This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org"
LICENSE_URL = "https://openfontlicense.org"
RELEASED = "2026-12-26"  # fixed font timestamp, so builds are reproducible

UPM = 1000
U = 150  # one grid unit; m = 6, n = 4, f r t = 3, i l = 2
XH, CAP, ASC, DESC = 540, 720, 820, -215
OV = 12  # overshoot of round letters
LINE_TOP, LINE_BOTTOM = 950, -250  # line box used by hhea, OS/2 typo and win metrics
ITALIC_ANGLE = 10

UNDERLINE_Y, UNDERLINE_SIZE = -96, 66  # one thickness for all styles, so mixed-weight links match
STRIKE_Y, STRIKE_SIZE = 330, {False: 60, True: 80}  # size keyed by bold
