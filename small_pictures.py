"""Draws the three small pictures in my README. Usage: python3 small_pictures.py <folder>"""
import sys
from pathlib import Path

CALM = '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
OPEN = '<svg xmlns="http://www.w3.org/2000/svg"'

# A waving hand with a sleeve in the colour of my hijab.
FINGERS = 'M43 60L34 33M53 56L49 24M64 56L66 24M74 60L81 34M42 78L25 64'
hand = f'''{OPEN} viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="Waving hand">
<style>.hand{{animation:wave 2.4s ease-in-out infinite;transform-origin:62px 104px}}.lines{{animation:show 2.4s ease-in-out infinite}}
@keyframes wave{{0%,60%,100%{{transform:rotate(0)}}10%,30%,50%{{transform:rotate(14deg)}}20%,40%{{transform:rotate(-10deg)}}}}
@keyframes show{{0%,60%,100%{{opacity:0}}10%,50%{{opacity:1}}}}{CALM}</style>
<g class="lines" fill="none" stroke="#7c86ff" stroke-width="5" stroke-linecap="round"><path d="M10 40Q8 26 17 15M104 24Q114 34 113 48"/></g>
<g class="hand" stroke-linecap="round" stroke-linejoin="round">
<g fill="none" stroke="#d99f74"><path d="{FINGERS}" stroke-width="17"/></g><path d="M37 62Q37 54 58 54T80 60Q82 98 60 98T37 78Z" fill="#f5cba7" stroke="#d99f74" stroke-width="5"/>
<path d="{FINGERS}" fill="none" stroke="#f5cba7" stroke-width="12"/><path d="M42 62H76V84H42Z" fill="#f5cba7"/>
<path d="M50 74Q60 82 72 74" fill="none" stroke="#d99f74" stroke-width="3.500"/>
<rect x="38" y="92" width="44" height="22" rx="8" fill="#4f39f6"/><path d="M42 98H78" stroke="#a3b3ff" stroke-width="4"/></g></svg>
'''

# Me, peeking over my laptop.
peek = f'''{OPEN} viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="A girl in a hijab peeking over her laptop">
<style>.me{{animation:peek 5s ease-in-out infinite}}.eye{{animation:blink 3.6s infinite;transform-box:fill-box;transform-origin:center}}.l,.r{{animation:tap .45s ease-in-out infinite alternate}}.r{{animation-delay:-.45s}}
@keyframes peek{{0%,100%{{transform:translateY(2px)}}45%,60%{{transform:translateY(-3px)}}}}@keyframes blink{{0%,92%,100%{{transform:scaleY(1)}}96%{{transform:scaleY(.1)}}}}@keyframes tap{{to{{transform:translateY(-3px)}}}}{CALM}</style>
<g class="me"><path d="M60 6C33 6 22 26 22 50C22 72 28 84 24 104H96C92 84 98 72 98 50C98 26 87 6 60 6Z" fill="#7c86ff"/>
<ellipse cx="60" cy="50" rx="26.500" ry="30" fill="#4f39f6"/><ellipse cx="60" cy="53" rx="26" ry="28.500" fill="#f5cba7"/>
<g class="eye"><ellipse cx="49" cy="51.500" rx="4.300" ry="5.400" fill="#9a6232"/><circle cx="50.400" cy="49.400" r="1.500" fill="#fff"/></g><g class="eye"><ellipse cx="71" cy="51.500" rx="4.300" ry="5.400" fill="#9a6232"/><circle cx="72.400" cy="49.400" r="1.500" fill="#fff"/></g>
<path d="M42 39q6-4 12-1M66 38q6-3 12 1" stroke="#8a6248" stroke-width="2.600" fill="none" stroke-linecap="round"/><g fill="#ff9d9d" opacity=".65"><circle cx="41" cy="62" r="5"/><circle cx="79" cy="62" r="5"/></g>
<path d="M51 64Q60 73 69 64" fill="none" stroke="#a1493f" stroke-width="3.500" stroke-linecap="round"/></g>
<rect x="20" y="74" width="80" height="38" rx="7" fill="url(#lid)" stroke="#a3b3ff" stroke-width="3"/><defs><linearGradient id="lid" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4f39f6"/><stop offset="1" stop-color="#155dfc"/></linearGradient></defs>
<path transform="translate(60 93) scale(.95) translate(-203 -211)" d="M184 200V222M184 211H196M196 200V222M222 211A9 11 0 1 1 204 211A9 11 0 1 1 222 211M216 217L223 224" fill="none" stroke="#fff" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="8" y="110" width="104" height="8" rx="4" fill="#a3b3ff"/><circle class="l" cx="15" cy="104" r="8" fill="#f5cba7"/><circle class="r" cx="105" cy="104" r="8" fill="#f5cba7"/></svg>
'''

# A line with a light travelling along it.
line = f'''{OPEN} viewBox="0 0 1200 12" width="1200" height="12" role="img" aria-label="">
<defs><linearGradient id="bar"><stop offset="0" stop-color="#4f39f6" stop-opacity="0"/><stop offset=".12" stop-color="#4f39f6"/><stop offset=".5" stop-color="#7c86ff"/><stop offset=".88" stop-color="#155dfc"/><stop offset="1" stop-color="#155dfc" stop-opacity="0"/></linearGradient>
<linearGradient id="tail"><stop offset="0" stop-color="#8ec5ff" stop-opacity="0"/><stop offset="1" stop-color="#8ec5ff"/></linearGradient></defs>
<style>.light{{animation:go 6s ease-in-out infinite alternate}}.a{{animation:face 12s step-end infinite}}.b{{animation:face 12s step-end -6s infinite}}
@keyframes go{{from{{transform:translateX(150px)}}to{{transform:translateX(1050px)}}}}@keyframes face{{0%{{opacity:1}}50%,100%{{opacity:0}}}}{CALM}</style>
<rect y="4" width="1200" height="4" rx="2" fill="url(#bar)"/>
<g class="light"><rect class="a" x="-150" y="3.500" width="150" height="5" rx="2.500" fill="url(#tail)"/><rect class="b" x="-150" y="3.500" width="150" height="5" rx="2.500" fill="url(#tail)" transform="scale(-1 1)"/><circle cy="6" r="5" fill="#8ec5ff"/></g></svg>
'''

folder = Path(sys.argv[1])
folder.mkdir(parents=True, exist_ok=True)
for name, picture in {'hand': hand, 'peek': peek, 'line': line}.items():
    (folder / f'{name}.svg').write_text(picture)
