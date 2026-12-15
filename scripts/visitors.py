"""Draws assets/links/visitors.svg: a pill with an eye icon and the profile view count.
The count comes from komarev.com. Reading it from here does not add a view: that counter
only counts requests from GitHub's image proxy. Standard library only.

Usage: python3 scripts/visitors.py <github-user> <output.svg>
"""
import os
import re
import sys
import urllib.request

login, out = sys.argv[1], sys.argv[2]
req = urllib.request.Request(f"https://komarev.com/ghpvc/?username={login.lower()}&style=flat",
                             headers={"User-Agent": "profile-visitors-reader"})
svg = urllib.request.urlopen(req, timeout=30).read().decode()
nums = [t for t in re.findall(r">([\d,]+)<", svg)]
if not nums:
    raise SystemExit("could not read the view count")
count = int(nums[-1].replace(",", ""))

text = f"{count:,} visitors"
W_CHAR = 7.0                      # average glyph width at 13px
tw = len(text) * W_CHAR
pw = round(12 + 16 + 6 + tw + 13)  # padding, eye, gap, text, padding
W, H, ph = pw + 4, 56, 28
y0 = (H - ph) / 2
eye = ('<path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0"/>'
       '<path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6"/>')
o = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{text}">'
     '<style>.r{animation:p 5s linear infinite}@keyframes p{0%,58%,72%,100%{stroke:#7c6bd6;stroke-opacity:.6}61%,64%{stroke:#ffd88a;stroke-opacity:1}}</style>'
     f'<rect class="r" x="2" y="{y0}" width="{pw - 1}" height="{ph}" rx="{ph / 2}" fill="#14123a" stroke="#7c6bd6" stroke-opacity=".6" stroke-width="1"/>'
     f'<g transform="translate(13 {H / 2 - 8}) scale(.6667)" fill="none" stroke="#b8b5e6" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{eye}</g>'
     f'<text x="35" y="{H / 2 + 4.5}" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="13" fill="#e8e6ff">{text}</text>'
     '</svg>')
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
old = open(out).read() if os.path.exists(out) else ""
if old != o:
    open(out, "w").write(o)
print(f"{count:,} visitors")
