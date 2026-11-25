"""Trilingual time cards (English / Hindi / Urdu). Rules (user, 2026-11-19): English and Hindi lines use ENGLISH numerals (7, 4, 3);
the URDU line uses Urdu/Persian numerals (۷ ۴ ۳, U+06F0 block, not Arabic-Indic U+0660). Rendered with headless Chrome so Devanagari and Urdu shaping/RTL are correct."""
import subprocess, tempfile
from pathlib import Path

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CARDS = {  # key = the Hindi card key used in build_ep1_sequence.SEQ
    "७ साल पहले": ("AUGUST 2015", "अगस्त 2015", "اگست 2015"),
    "कॉलेज के दिन": ("AUGUST 2016", "अगस्त 2016", "اگست 2016"),
    "4 साल पहले": ("NOVEMBER 2018", "नवंबर 2018", "نومبر 2018"),
    "कुछ हफ़्ते बाद": ("DECEMBER 2018", "दिसंबर 2018", "دسمبر 2018"),
    "अगली सुबह": ("NEXT MORNING", "अगली सुबह", "اگلی صبح"),
    "उसी रात": ("THAT NIGHT", "उसी रात", "اسی رات"),
}
HTML = """<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600&family=Noto+Sans+Devanagari:wght@600;700&family=Noto+Naskh+Arabic:wght@600;700&display=block" rel="stylesheet">
<style>
html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#06070a}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,#1b2130 0%,#0e1118 52%,#040507 100%)}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 50%,rgba(0,0,0,.6) 100%)}
.w{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#f6f2e8}
.en{font:600 104px 'Oswald','Bahnschrift','Arial Narrow',sans-serif;letter-spacing:12px;text-transform:uppercase;padding-left:12px;text-shadow:0 2px 14px rgba(0,0,0,.8)}
.rule{width:200px;height:2px;background:linear-gradient(90deg,transparent,#c9aa68,transparent);margin:22px 0 30px}
.hi{font:700 70px 'Noto Sans Devanagari','Nirmala UI',sans-serif;color:#efe9da;margin-bottom:14px;line-height:1.25}
.ur{font:700 76px 'Noto Naskh Arabic','Segoe UI',serif;color:#e7e0cf;direction:rtl;unicode-bidi:isolate;line-height:1.7}
</style><div class="bg"></div><div class="vig"></div>
<div class="w"><div class="en">%s</div><div class="rule"></div><div class="hi" lang="hi">%s</div><div class="ur" lang="ur" dir="rtl">%s</div></div>"""

def card_png(key, path):
    en, hi, ur = CARDS[key]
    with tempfile.TemporaryDirectory() as d:
        h = Path(d) / "c.html"
        h.write_text(HTML.replace("%%", "%").replace("%s", en, 1).replace("%s", hi, 1).replace("%s", ur, 1), encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=8000", "--window-size=1280,720", "--force-device-scale-factor=2", f"--screenshot={path}", h.as_uri()],
                       check=True, capture_output=True, timeout=60)


MERIT = """<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#d9d2bf}
.b{margin:70px 110px;height:580px;background:#f4efe2;border:10px solid #5a4630;box-shadow:0 0 0 6px #3b2e1f;padding:36px 60px;font-family:'Segoe UI',Arial,sans-serif;color:#1f1a14}
h1{margin:0 0 6px;font:700 46px 'Segoe UI';letter-spacing:5px;text-align:center}
h2{margin:0 0 30px;font:500 26px 'Segoe UI';text-align:center;color:#5a4630;letter-spacing:3px}
.r{display:flex;justify-content:space-between;font:600 52px 'Segoe UI';padding:20px 0;border-top:3px solid #b7ab8f}
.r span:last-child{font-weight:700}
</style><div class="b"><h1>MERIT LIST</h1><h2>B.TECH CHEMICAL ENGINEERING &middot; TOP RANKS</h2>
<div class="r"><span>1.&nbsp; SAMREEN FATIMA</span><span>9.4</span></div>
<div class="r"><span>2.&nbsp; SUBHAN UR REHMAN</span><span>9.1</span></div></div>"""

def merit_png(path):
    with tempfile.TemporaryDirectory() as d:
        h = Path(d) / "m.html"
        h.write_text(MERIT, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1280,720", "--force-device-scale-factor=2", f"--screenshot={path}", h.as_uri()],
                       check=True, capture_output=True, timeout=60)


def _shot(html, path):
    with tempfile.TemporaryDirectory() as d:
        h = Path(d) / "x.html"
        h.write_text(html, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=8000", "--window-size=1280,720", "--force-device-scale-factor=2",
                        f"--screenshot={path}", h.as_uri()], check=True, capture_output=True, timeout=60)


def title_png(path):
    html = HTML.replace("%s", "SUBHAN", 1)
    html = html.replace('<div class="en">SUBHAN</div>', '<div class="en" style="font-size:112px;letter-spacing:26px;padding-left:26px">SUBHAN</div><div class="en" style="font-size:44px;letter-spacing:14px;margin-top:-6px">THE GHOST RETURNS</div>', 1)
    html = html.replace("%s", "एपिसोड 1 · वादा", 1).replace("%s", "قسط 1 · وعدہ", 1)
    _shot(html, path)


def end_png(path):
    html = HTML.replace("%s", "TO BE CONTINUED", 1).replace("%s", "जारी रहेगा", 1).replace("%s", "جاری ہے", 1)
    _shot(html, path)
