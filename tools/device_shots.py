"""Open the device check page in Edge, Chrome and Firefox, and save what each one measures and draws.

Made for .github/workflows/windows.yml, which installs Selenium. Pictures and reports go to shots/.
It fails if the page reports a problem or ignores the scale.
The browsers open real windows, because hidden ones can draw text differently.
"""

import ctypes
import sys
from base64 import b64decode
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

ROOT = Path(__file__).resolve().parent.parent
PAGE = (ROOT / "playground/check/index.html").as_uri()
OUT = ROOT / "shots"
SCALES = (1, 1.5)  # Windows calls these 100% and 150%


def smoothing():
    """How Windows is set to smooth text. Browsers follow this."""
    on, kind = ctypes.c_int(), ctypes.c_int()
    ctypes.windll.user32.SystemParametersInfoW(0x4A, 0, ctypes.byref(on), 0)
    ctypes.windll.user32.SystemParametersInfoW(0x200A, 0, ctypes.byref(kind), 0)
    return {0: "off", 1: "grayscale", 2: "ClearType"}[kind.value if on.value else 0]


def chromium(browser, options, scale):
    options.add_argument(f"--force-device-scale-factor={scale}")
    driver = browser(options=options)
    shot = lambda: b64decode(driver.execute_cdp_cmd("Page.captureScreenshot", {"captureBeyondViewport": True})["data"])
    return driver, shot


def firefox(scale):
    options = webdriver.FirefoxOptions()
    options.set_preference("layout.css.devPixelsPerPx", str(scale))
    driver = webdriver.Firefox(options=options)
    return driver, driver.get_full_page_screenshot_as_png


BROWSERS = {
    "edge": lambda scale: chromium(webdriver.Edge, webdriver.EdgeOptions(), scale),
    "chrome": lambda scale: chromium(webdriver.Chrome, webdriver.ChromeOptions(), scale),
    "firefox": firefox,
}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    text = smoothing()
    bad = []
    for name, start in BROWSERS.items():
        for scale in SCALES:
            driver, shot = start(scale)
            try:
                driver.set_window_size(1000, 740)
                driver.get(PAGE)
                WebDriverWait(driver, 20).until(lambda d: d.execute_script("return measured.rows.length"))
                driver.execute_async_script("document.fonts.ready.then(() => arguments[0]())")
                driver.execute_script("measure()")
                version = driver.capabilities["browserVersion"]
                report = driver.execute_script("return document.getElementById('results').value").split("\n\n")
                report = f"{name} {version} at {scale:.0%}, text smoothing {text}\n" + "\n\n".join(report[:2])
                file = OUT / f"{name}-{scale:.0%}".replace("%", "")
                file.with_suffix(".txt").write_text(report + "\n", encoding="utf-8")
                file.with_suffix(".png").write_bytes(shot())
                print(report, end="\n\n", flush=True)
                if "PROBLEM: " in report or f", scale {scale}\n" not in report:
                    bad.append(file.name)
            finally:
                driver.quit()
    if bad:
        sys.exit(f"Problems in: {', '.join(bad)}")
