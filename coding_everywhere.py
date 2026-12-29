"""Draws "coding everywhere": the same girl typing in five different places. Usage: python3 coding_everywhere.py coding-everywhere.svg"""
import random
import sys

random.seed(7)
SLOT, FADE = 5, 0.6  # seconds in each place, and for the change between two places


HOOD = 'M200 60C171 60 158 82 158 108C158 130 166 146 176 156H224C234 146 242 130 242 108C242 82 229 60 200 60Z'
SCARF, SHADE = '#7c86ff', '#615fff'
STYLE = sys.argv[2] if len(sys.argv) > 2 else 'B'
FRAME, LENS = {'coral': ('#ff6467', '#9f2d4a'), 'white': ('#ffffff', '#155dfc'), 'gold': ('#f0b100', '#7b4a24')}[sys.argv[3] if len(sys.argv) > 3 else 'white']
# A: wrapped neatly around the neck. B: one end falls over the shoulder. C: one smooth piece.
HIJAB = {
    'A': f'<path d="{HOOD}" fill="{SCARF}"/>',
    'B': f'<path d="{HOOD}" fill="{SCARF}"/>',
    'C': f'<path d="M200 60C171 60 158 82 158 108C158 128 160 142 156 156C152 172 172 184 200 184S248 172 244 156C240 142 242 128 242 108C242 82 229 60 200 60Z" fill="{SCARF}"/>',
}
CHIN = {
    'A': f'<path d="M168 146C168 138 178 138 184 142Q200 150 216 142C222 138 232 138 232 146V158C232 170 216 175 200 175S168 170 168 158Z" fill="{SCARF}"/>'
         f'<path d="M170 156Q186 168 228 152" fill="none" stroke="{SHADE}" stroke-width="2.500" stroke-linecap="round" opacity=".7"/>',
    'B': f'<path d="M168 146C168 138 178 138 184 142Q200 150 216 142C222 138 232 138 232 146V154C240 164 246 184 243 206Q242 214 234 213L222 211Q214 210 214 202C214 186 206 176 190 172C176 168 168 164 168 156Z" fill="{SCARF}"/>'
         f'<path d="M174 153C196 160 222 168 230 204" fill="none" stroke="{SHADE}" stroke-width="2.500" stroke-linecap="round" opacity=".7"/>',
    'C': '',
}


def head(glasses=False, muffs=False):
    eyes = (
        f'<path d="M174 105h52" stroke="{FRAME}" stroke-width="4" stroke-linecap="round"/><g fill="{LENS}" stroke="{FRAME}" stroke-width="3"><rect x="177" y="101" width="20" height="16" rx="7"/><rect x="203" y="101" width="20" height="16" rx="7"/></g>'
        '<path d="M182 106.500h5M208 106.500h5" stroke="#fff" stroke-width="2.500" stroke-linecap="round" opacity=".85"/>'
        if glasses else
        '<g class="workN" fill="#312c85"><ellipse class="eye" cx="188" cy="109" rx="4" ry="5.4"/><ellipse class="eye" cx="212" cy="109" rx="4" ry="5.4"/></g>'
        '<path class="sayN" d="M182 111q6-9 12 0M206 111q6-9 12 0" stroke="#312c85" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
        '<path d="M181 98q6-4 12-1M207 97q6-3 12 1" stroke="#6b4a3a" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    )
    ears = (
        '<path d="M160 104C160 48 240 48 240 104" fill="none" stroke="#fff" stroke-width="6"/>'
        '<rect x="150" y="94" width="18" height="30" rx="9" fill="#fff"/><rect x="232" y="94" width="18" height="30" rx="9" fill="#fff"/>'
        if muffs else ''
    )
    return f'''{HIJAB[STYLE]}
<ellipse cx="200" cy="108" rx="28" ry="32.500" fill="#4f39f6"/><ellipse cx="200" cy="111" rx="27.500" ry="31" fill="#f5cba7"/>
{CHIN[STYLE]}
{eyes}<g fill="#ff9d9d" opacity=".6"><circle cx="180" cy="122" r="5"/><circle cx="220" cy="122" r="5"/></g>
<path class="workN" d="M191 123Q200 133 209 123" fill="none" stroke="#a1493f" stroke-width="3" stroke-linecap="round"/><g class="sayN"><path d="M187 121Q200 125 213 121Q211 137 200 137T187 121Z" fill="#a1493f"/><path d="M189.500 122Q200 125.500 210.500 122L209.500 126Q200 129 190.500 126Z" fill="#fff"/></g>{ears}'''


def girl(top, edge, legs, legs_edge, shoes, hands, helmet=False, float_=False, **extras):
    limb = lambda d, colour, line, width: (
        f'<path d="{d}" stroke="{line}" stroke-width="{width + 5}"/><path d="{d}" stroke="{colour}" stroke-width="{width}"/>'
    )
    face = head(**extras)
    if helmet:
        face = (
            '<rect x="140" y="92" width="16" height="30" rx="7" fill="#615fff"/><rect x="244" y="92" width="16" height="30" rx="7" fill="#615fff"/>'
            f'<circle cx="200" cy="106" r="52" fill="#193cb8"/><g clip-path="url(#glass)">{face}</g>'
            '<circle cx="200" cy="106" r="51" fill="#bedbff" fill-opacity=".1" stroke="#fff" stroke-width="6"/>'
            '<path d="M163 92Q169 72 186 66" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".85"/>'
            '<rect x="166" y="152" width="68" height="13" rx="6.5" fill="#a3b3ff"/>'
        )
    face = f'<g transform="translate(200 160) scale({".9 .92" if helmet else ".87 .94"}) translate(-200 -160)">{face}</g>'
    return f'''<g class="{'float' if float_ else 'sit'}">
{'<rect x="159" y="150" width="82" height="70" rx="18" fill="#615fff"/>' if helmet else '<ellipse cx="200" cy="270" rx="66" ry="7" fill="#1e1a4d" opacity=".22"/>'}
<rect x="172" y="152" width="56" height="90" rx="22" fill="{top}"/>
<g fill="none" stroke-linecap="round"><path d="M168 247H232" stroke="{legs}" stroke-width="20"/>{limb('M184 240Q146 238 147 254Q156 265 210 258', legs, legs_edge, 15)}{limb('M216 240Q254 238 253 254Q244 265 190 258', legs, legs_edge, 15)}
<path d="M184 261L170 259M216 261L230 259" stroke="{shoes}" stroke-width="13"/></g>
<ellipse class="glow" cx="200" cy="186" rx="24" ry="10" fill="#8ec5ff"/>
<g class="{'' if helmet else 'nod'}">{face}</g>
<g fill="none" stroke-linecap="round">{limb('M178 174Q157 192 163 219', top, edge, 12)}<g class="workN">{limb('M222 174Q243 192 237 219', top, edge, 12)}</g></g>
<circle class="l" cx="165" cy="231" r="8" fill="{hands}"/><g class="workN"><circle class="r" cx="235" cy="231" r="8" fill="{hands}"/></g>
<rect x="158" y="236" width="84" height="7" rx="3.5" fill="#a3b3ff"/>
<rect x="167" y="190" width="66" height="47" rx="6" fill="url(#lid)" stroke="#a3b3ff" stroke-width="2.5"/>
<path transform="translate(200 213.500) scale(.88) translate(-203 -211)" d="M184 200V222M184 211H196M196 200V222M222 211A9 11 0 1 1 204 211A9 11 0 1 1 222 211M216 217L223 224" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<g class="sayN"><g class="wave" fill="none" stroke-linecap="round">{limb('M222 175Q250 194 262 163', top, edge, 12)}
<path d="M259 150l-3-11M264 148v-13M269 150l4-11M257 156l-8-4" stroke="{hands}" stroke-width="5.500"/><circle cx="264" cy="154" r="8.500" fill="{hands}"/></g></g>
</g>'''


def bubble(words, x, y, tail):
    """A speech bubble; tail is 1 when it points right and -1 when it points left."""
    way = ' direction="rtl"' if words > 'z' else ''  # Arabic reads from right to left
    return (
        f'<g class="sayN"><g transform="translate({x} {y})"><g class="popN"><path d="M{26 * tail} 10L{54 * tail} 31L{8 * tail} 18Z" fill="#fff"/>'
        f'<rect x="-46" y="-21" width="92" height="42" rx="21" fill="#fff"/>'
        f'<text y="8"{way} text-anchor="middle" font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-size="23" font-weight="700" fill="#4f39f6">{words}</text></g></g></g>'
    )


CODE = 'M-24 -12l-13 12l13 12M2 -12l13 12l-13 12M-7 -16l-8 32'
BRACES = 'M-12 -20q-9 0-9 8v6q0 6-6 6q6 0 6 6v6q0 8 9 8M12 -20q9 0 9 8v6q0 6 6 6q-6 0-6 6v6q0 8-9 8'


def symbol(shape, x, y, colour, delay=0):
    return (
        f'<g class="workN" transform="translate({x} {y})"><path class="up" style="animation-delay:-{delay}s" d="{shape}" fill="none" '
        f'stroke="{colour}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>'
    )


def dots(count, css, area, sizes, colour='#fff', seconds=4):
    x0, y0, x1, y1 = area
    return f'<g fill="{colour}">' + ''.join(
        f'<circle class="{css}" cx="{random.randint(x0, x1)}" cy="{random.randint(y0, y1)}" r="{random.choice(sizes)}" style="animation-delay:-{random.random() * seconds:.1f}s"/>'
        for _ in range(count)
    ) + '</g>'


def sky(name):
    return f'<rect width="400" height="300" fill="url(#{name})"/>'


SUIT = dict(top='#eef2ff', edge='#c6d2ff', legs='#eef2ff', legs_edge='#c6d2ff', shoes='#615fff', hands='#615fff', helmet=True, float_=True)

space = f'''{sky('space')}
<path d="M-20 90Q60 30 140 70T300 40T430 90V-20H-20Z" fill="#312c85" opacity=".55"/><path d="M430 210Q350 180 290 225T150 262T120 320H430Z" fill="#312c85" opacity=".5"/>
{dots(30, 'star', (12, 10, 388, 290), [1.2, 1.6, 2.2])}
<circle cx="52" cy="272" r="62" fill="#2b7fff"/><g clip-path="url(#earth)" fill="#8ec5ff"><path d="M4 236q18-14 32-4t18 4q12 8 0 18t-26 8t-26-8t2-18ZM66 262q14-10 26 0t10 16t-22 10t-20-10t6-16ZM18 288q14-6 22 2t-4 16h-24q-6-12 6-18Z"/></g>
<g class="bob"><circle cx="332" cy="66" r="25" fill="#7c86ff"/><path d="M309 57q22 9 46 0M308 72q24 9 48 0" stroke="#a3b3ff" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M310 78C286 92 292 98 316 90S378 58 372 48S354 48 352 50" fill="none" stroke="#e0e7ff" stroke-width="5" stroke-linecap="round"/></g>
{symbol(CODE, 92, 160, '#bedbff')}{symbol(BRACES, 312, 180, '#bedbff', 2)}
{girl(**SUIT)}'''

beach = f'''{sky('day')}
<circle cx="336" cy="56" r="34" fill="#fff085" opacity=".5" class="glow"/><circle cx="336" cy="56" r="24" fill="#ffd230"/>
<g fill="#fff" class="drift"><path d="M150 44a13 13 0 0 1 24-6a10 10 0 0 1 16 8a8 8 0 0 1-2 15h-38a9 9 0 0 1 0-17Z"/><path d="M262 96a9 9 0 0 1 17-4a7 7 0 0 1 11 6a6 6 0 0 1-1 10h-27a6 6 0 0 1 0-12Z" opacity=".8"/></g>
<rect y="150" width="400" height="80" fill="#2b7fff"/>
<g class="bob"><path d="M318 152h50l-9 13h-32Z" fill="#fff"/><path d="M341 148V112L364 148Z" fill="#7c86ff"/><path d="M337 148V120L320 148Z" fill="#e0e7ff"/></g>
<path class="drift" d="M-40 172q12-8 24 0t24 0t24 0M60 186q12-8 24 0t24 0M270 180q12-8 24 0t24 0t24 0M160 168q12-8 24 0t24 0" fill="none" stroke="#bedbff" stroke-width="4" stroke-linecap="round"/>
<path d="M0 212Q60 196 120 208T250 206T400 204V300H0Z" fill="#fff"/><path d="M0 219Q60 203 120 215T250 213T400 211V300H0Z" fill="#ffe2a8"/>
<path d="M78 92L92 268" stroke="#a65f00" stroke-width="6" stroke-linecap="round"/><g transform="rotate(-5 78 92)"><path d="M12 98A66 62 0 0 1 144 98Z" fill="#fff"/><path d="M12 98A66 62 0 0 1 78 36Q40 56 36 98ZM60 98Q60 58 78 36Q96 58 96 98ZM144 98A66 62 0 0 0 78 36Q116 56 120 98Z" fill="#4f39f6"/></g>
<g><path d="M300 246h30l-5 34h-20Z" fill="#ff9d6c"/><ellipse cx="315" cy="246" rx="15" ry="4" fill="#ffd6a5"/><path d="M318 246l9-26l10-3" fill="none" stroke="#615fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>
<g fill="#ff8a80"><path d="M358 272l5 2.500l1 5.500l-4 4h-5l-4-4l1-5.500Z"/></g>
{symbol(CODE, 306, 118, '#fff', 1)}
{girl('#ffffff', '#c6d2ff', '#4f39f6', '#372aac', '#ffffff', '#f5cba7', glasses=True)}'''

pyramids = f'''{sky('sunset')}
<circle cx="120" cy="150" r="46" fill="#fff085" opacity=".45" class="glow"/><circle cx="120" cy="150" r="34" fill="#ffe08a"/>
<path class="drift" d="M130 60q7-8 13 0q7-8 13 0M166 42q6-7 11 0q6-7 11 0M250 74q5-6 9 0q5-6 9 0" fill="none" stroke="#312c85" stroke-width="3" stroke-linecap="round"/>
<path d="M232 226L322 86L412 226Z" fill="#f0b46a"/><path d="M322 86L412 226H346Z" fill="#c98445"/><path d="M322 86L306 111L324 117L340 113Z" fill="#ffe2a8"/>
<path d="M-6 226L62 122L130 226Z" fill="#e5a65c"/><path d="M62 122L130 226H80Z" fill="#b87638"/>
<path d="M273 162h66M258 186h84M243 209h101M32 180h40M16 204h60" stroke="#c98445" stroke-width="2.500" opacity=".55"/>
<path d="M0 224Q90 206 190 222T400 214V300H0Z" fill="#eebb78"/><path d="M0 262Q110 240 220 258T400 246V300H0Z" fill="#e2a55f"/>
<path d="M44 280Q52 236 42 196" fill="none" stroke="#7b4a24" stroke-width="9" stroke-linecap="round"/><g class="sway" fill="none" stroke="#2f8f6b" stroke-width="8" stroke-linecap="round" style="transform-origin:42px 194px"><path d="M42 194Q22 172 2 184M42 194Q60 172 82 186M42 194Q26 160 12 156M42 194Q58 160 74 158M42 194Q42 172 44 154"/></g>
{symbol(BRACES, 278, 118, '#fff', 1)}
{girl('#a3b3ff', '#7c86ff', '#312c85', '#1e1a4d', '#ffffff', '#f5cba7')}'''

fish = lambda x, y, colour, css: (
    f'<g class="{css}"><g transform="translate({x} {y})"><path d="M-20 0Q-4-15 14 0Q-4 15-20 0Z" fill="{colour}"/><path d="M10 0L25-10V10Z" fill="{colour}"/><circle cx="-10" cy="-2" r="2.200" fill="#162456"/></g></g>'
)
sea = f'''{sky('deep')}
<path class="glow" d="M60-10L10 230H80L110-10ZM180-10L170 250H250L220-10ZM300-10L340 230H410L350-10Z" fill="#8ec5ff" opacity=".18"/>
{fish(110, 70, '#ffb86a', 'swim')}{fish(330, 110, '#ff9d9d', 'swim slow')}{fish(290, 44, '#a3b3ff', 'swim')}
<path d="M0 256Q80 236 170 252T400 244V300H0Z" fill="#1447e6"/><path d="M0 276Q120 258 230 274T400 266V300H0Z" fill="#193cb8"/>
<g class="glow"><rect x="308" y="162" width="66" height="96" rx="8" fill="#fff085" opacity=".45"/></g><rect x="316" y="170" width="50" height="86" rx="4" fill="#4f39f6" stroke="#c6d2ff" stroke-width="4"/><path d="M326 182h30v24h-30ZM326 216h30v28h-30Z" fill="#7c86ff"/><circle cx="357" cy="212" r="3.500" fill="#ffd230"/>
<g class="sway" fill="none" stroke-width="8" stroke-linecap="round" style="transform-origin:60px 266px"><path d="M40 266Q26 240 42 220T36 174" stroke="#00bba7"/><path d="M62 268Q76 246 62 226T72 192" stroke="#46ecd5"/><path d="M86 266Q76 252 88 238" stroke="#00bba7"/></g>
<path d="M108 270q-4-16-14-20M108 270q0-18 4-26M108 270q6-12 16-16" stroke="#ff9d9d" stroke-width="7" fill="none" stroke-linecap="round"/>
{dots(16, 'rise', (20, 250, 380, 300), [2.500, 4, 6], '#dff2fe', 5)}
{symbol(CODE, 106, 140, '#dff2fe', 1)}
{girl(**SUIT)}'''

pine = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><rect x="-5" y="-6" width="10" height="16" fill="#7b4a24"/><path d="M0-92L26-48H-26ZM0-68L32-24H-32ZM0-42L38 0H-38Z" fill="#0f766e"/><path d="M0-92L10-75H-10ZM0-68L10-52H-10ZM0-42L10-28H-10Z" fill="#fff"/></g>'
snow = f'''{sky('night')}
<g class="glow" fill="none" stroke-linecap="round"><path d="M-10 70Q80 20 170 60T420 30" stroke="#46ecd5" stroke-width="20" opacity=".45"/><path d="M-10 96Q90 50 190 84T420 58" stroke="#7c86ff" stroke-width="16" opacity=".6"/></g>
{dots(12, 'star', (10, 8, 390, 90), [1.2, 1.8])}
<path d="M-30 236L78 104L176 236Z" fill="#51607f"/><path d="M78 104L50 138L66 134L78 148L92 134L104 139Z" fill="#fff"/><path d="M200 236L318 84L440 236Z" fill="#62748e"/><path d="M318 84L284 128L302 122L318 140L336 122L353 128Z" fill="#fff"/>
<path d="M0 226Q100 204 210 222T400 214V300H0Z" fill="#dbe6ff"/><path d="M0 256Q120 236 230 252T400 244V300H0Z" fill="#f8faff"/>
{pine(44, 256, 1)}{pine(98, 238, 0.6)}{pine(364, 252, 1.05)}
<g><path d="M290 252h26v22q0 5-5 5h-16q-5 0-5-5Z" fill="#ff6467"/><path d="M316 257q10 0 10 8t-10 8" fill="none" stroke="#ff6467" stroke-width="4"/><path class="up" d="M298 246q-5-7 0-13t0-13M309 246q-5-7 0-13t0-13" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>
{symbol(BRACES, 290, 140, '#fff', 1)}
{girl('#155dfc', '#8ec5ff', '#312c85', '#1e1a4d', '#ffffff', '#ff6467', muffs=True)}
{dots(36, 'fall', (-10, -30, 400, 0), [1.8, 2.500, 3.500], '#fff', 6)}'''

SCENES = [
    space + bubble('Hey!', 98, 62, 1),
    beach + bubble('Hi!', 312, 62, -1),
    pyramids + bubble('أهلاً!', 98, 62, 1),
    sea + bubble('Hello!', 98, 72, 1),
    snow + bubble('Salut!', 98, 62, 1),
]
total = SLOT * len(SCENES)
at = lambda seconds: f'{100 * seconds / total:.3f}%'
css = f'@keyframes w0{{0%,{at(SLOT + FADE)}{{opacity:1}}{at(SLOT + FADE + 0.01)},{at(total - FADE - 0.01)}{{opacity:0}}{at(total - FADE)},100%{{opacity:1}}}}'
for i in range(1, len(SCENES)):
    start, end = i * SLOT, (i + 1) * SLOT
    # Each place fades in over the one before it; the last one fades out over the first.
    leave = f'{at(end + FADE)}{{opacity:1}}{at(end + FADE + 0.01)},100%{{opacity:0}}' if i < len(SCENES) - 1 else f'{at(end - FADE)}{{opacity:1}}100%{{opacity:0}}'
    css += f'@keyframes w{i}{{0%,{at(start)}{{opacity:0}}{at(start + FADE)}{{opacity:1}}{leave}}}'

for i in range(len(SCENES)):
    # She greets shortly after arriving, then goes back to work.
    hello, bye = i * SLOT + 0.7, i * SLOT + 3.2
    css += (
        f'@keyframes say{i}{{0%,{at(hello)}{{opacity:0}}{at(hello + 0.15)},{at(bye)}{{opacity:1}}{at(bye + 0.15)},100%{{opacity:0}}}}'
        f'@keyframes work{i}{{0%,{at(hello)}{{opacity:1}}{at(hello + 0.15)},{at(bye)}{{opacity:0}}{at(bye + 0.15)},100%{{opacity:1}}}}'
        f'@keyframes pop{i}{{0%,{at(hello)}{{transform:scale(.3)}}{at(hello + 0.25)}{{transform:scale(1.12)}}{at(hello + 0.4)},100%{{transform:none}}}}'
        f'.say{i}{{opacity:0;animation:say{i} {total}s linear infinite}}.work{i}{{animation:work{i} {total}s linear infinite}}.pop{i}{{animation:pop{i} {total}s linear infinite}}'
    )
    for name in ('say', 'work', 'pop'):
        SCENES[i] = SCENES[i].replace(f'{name}N"', f'{name}{i}"')

gradient = lambda name, *stops: f'<linearGradient id="{name}" x1="0" y1="0" x2="0" y2="1">' + ''.join(
    f'<stop offset="{i / (len(stops) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(stops)) + '</linearGradient>'

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="400" height="300" role="img" aria-label="A girl in a hijab waves hello and codes on her laptop in space, at the beach, by the pyramids, under the sea and in the snow">
<defs>{gradient('space', '#1e1a4d', '#1c398e')}{gradient('day', '#74d4ff', '#dff2fe')}{gradient('sunset', '#4f39f6', '#ff8a65', '#ffd6a5')}{gradient('deep', '#2b7fff', '#162456')}{gradient('night', '#162456', '#372aac')}
<linearGradient id="lid" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4f39f6"/><stop offset="1" stop-color="#155dfc"/></linearGradient>
<clipPath id="card"><rect width="400" height="300" rx="16"/></clipPath><clipPath id="earth"><circle cx="52" cy="272" r="62"/></clipPath><clipPath id="glass"><circle cx="200" cy="106" r="51"/></clipPath></defs>
<style>
.w{{animation:w0 {total}s linear infinite}}
.star{{animation:twinkle 4s ease-in-out infinite}}
.float{{animation:float 6s ease-in-out infinite;transform-origin:200px 170px}}
.nod{{animation:nod 3s ease-in-out infinite}}
.bob{{animation:nod 5s ease-in-out infinite}}
.eye{{animation:blink 4.5s infinite;transform-box:fill-box;transform-origin:center}}
.l,.r{{animation:tap .45s ease-in-out infinite alternate}}.r{{animation-delay:-.45s}}
.wave{{animation:wave .5s ease-in-out infinite alternate;transform-origin:226px 178px}}
.glow{{animation:glow 2.4s ease-in-out infinite alternate}}
.up{{animation:up 5s ease-out infinite}}
.drift{{animation:drift 9s ease-in-out infinite alternate}}
.sway{{animation:sway 4s ease-in-out infinite alternate}}
.swim{{animation:swim 9s linear infinite}}.slow{{animation-duration:14s}}
.rise{{animation:rise 5s linear infinite}}
.fall{{animation:fall 6s linear infinite}}
@keyframes twinkle{{50%{{opacity:.2}}}}
@keyframes float{{0%,100%{{transform:translateY(5px) rotate(-2.5deg)}}50%{{transform:translateY(-8px) rotate(2.5deg)}}}}
@keyframes nod{{50%{{transform:translateY(-3px)}}}}
@keyframes blink{{0%,93%,100%{{transform:scaleY(1)}}96%{{transform:scaleY(.1)}}}}
@keyframes tap{{to{{transform:translateY(-3.5px)}}}}
@keyframes wave{{from{{transform:rotate(-5deg)}}to{{transform:rotate(9deg)}}}}
@keyframes glow{{from{{opacity:.4}}to{{opacity:.8}}}}
@keyframes up{{0%{{opacity:0;transform:translateY(14px)}}20%,65%{{opacity:1}}100%{{opacity:0;transform:translateY(-14px)}}}}
@keyframes drift{{to{{transform:translateX(26px)}}}}
@keyframes sway{{from{{transform:rotate(-4deg)}}to{{transform:rotate(4deg)}}}}
@keyframes swim{{from{{transform:translateX(180px)}}to{{transform:translateX(-380px)}}}}
@keyframes rise{{0%{{opacity:0}}15%{{opacity:.7}}100%{{opacity:0;transform:translateY(-260px)}}}}
@keyframes fall{{to{{transform:translate(18px,340px)}}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.w:not(:first-child){{display:none}}}}
</style>
<g clip-path="url(#card)">{''.join(f'<g class="w" style="animation-name:w{i}">{scene}</g>' for i, scene in enumerate(SCENES))}</g></svg>
'''
open(sys.argv[1], 'w').write(svg)
