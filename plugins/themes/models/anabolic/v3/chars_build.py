# builds lib.svg (symbol library) + preview.html for the anabolic v3 characters
import re, random, pathlib
D = pathlib.Path(__file__).parent
K = '#0a0c14'  # ink

def r1(s):  # round all numbers to 1 decimal
    return re.sub(r'-?\d+\.\d+', lambda m: ('%.1f' % float(m.group())).rstrip('0').rstrip('.'), s)

# ---------- glyphs (cap height 100, impact-condensed) ----------
G = {
 'I': (22, 'M0 0H22V100H0Z'),
 'T': (50, 'M0 0H50V21H35V100H15V21H0Z'),
 'E': (42, 'M0 0H42V20H21V40H39V59H21V80H42V100H0Z'),
 'S': (48, 'M14 0H34Q48 0 48 14V32H28V19H20V34L44 51Q48 54 48 61V86Q48 100 34 100H14Q0 100 0 86V67H20V81H28V65L4 49Q0 46 0 39V14Q0 0 14 0Z'),
 'O': (50, 'M14 0H36Q50 0 50 14V86Q50 100 36 100H14Q0 100 0 86V14Q0 0 14 0ZM22 18V82H28V18Z'),
 'V': (52, 'M0 0H21L26 66L31 0H52L38 100H14Z'),
 'R': (50, 'M0 0H35Q49 0 49 14V38Q49 47 42 50Q50 53 50 62V100H29V64Q29 58 24 58H21V100H0ZM21 18V41H28V18Z'),
 'B': (50, 'M0 0H35Q49 0 49 14V37Q49 46 42 50Q50 54 50 63V86Q50 100 36 100H0ZM21 18V41H28V18ZM21 58V82H29V58Z'),
 'G': (50, 'M14 0H36Q50 0 50 14V34H29V19H21V81H29V62H25V46H50V100H38L36 93Q32 100 24 100H14Q0 100 0 86V14Q0 0 14 0Z'),
 'U': (50, 'M0 0H21V82H29V0H50V86Q50 100 36 100H14Q0 100 0 86Z'),
 'N': (50, 'M0 0H20L31 48V0H50V100H30L19 52V100H0Z'),
}
def shift(p, dx):
    out, cmd, i = [], '', 0
    for t in re.findall(r'[A-Za-z]|-?\d+\.?\d*', p):
        if t.isalpha():
            cmd, i = t, 0; out.append(t); continue
        v = float(t)
        if cmd in 'MLQCT' and i % 2 == 0 or cmd == 'H': v += dx
        i += 1; out.append(('%g' % v))
    return ''.join(x if x.isalpha() else ' ' + x for x in out).replace(' ', '', 0).strip()

def word(text, gap=6, space=24):
    x, ps = 0, []
    for ch in text:
        if ch == ' ': x += space; continue
        w, p = G[ch]; ps.append(shift(p, x)); x += w + gap
    w = x - gap
    d = re.sub(r' ?([A-Za-z]) ?', r'\1', ' '.join(ps))
    return w, d

sym = {}
def S(i, vb, body): sym[i] = (vb, body)

for t in ['ITS OVER', 'ITS BEGUN', 'TEST IS BEST', 'TEST', 'TREN']:
    w, d = word(t)
    S('glyph_' + t.lower().replace(' ', '_'), f'0 0 {w} 100', f'<path d="{d}"/>')

# ---------- stubble ----------
def stubble(n, inside, box, seed, ln=(3, 6), ang=(-0.5, 0.5)):
    random.seed(seed); out = []; x0, y0, x1, y1 = box; k = 0
    while k < n:
        x, y = random.uniform(x0, x1), random.uniform(y0, y1)
        if not inside(x, y): continue
        L = random.uniform(*ln); a = random.uniform(*ang)
        out.append('M%.0f %.0fl%.0f %.0f' % (x, y, L * a, L)); k += 1
    return ''.join(out)

# ---------- CHUD FACE (300x320, crying) ----------
# palette: phone-lit night
CL, CS, CD = '#d8e0f0', '#8f9cbc', '#4b5677'
head = 'M150 16C98 16 66 52 62 108C58 150 46 196 56 232C66 284 104 306 150 306C196 306 234 284 244 232C254 196 242 150 238 108C234 52 202 16 150 16Z'
def in_jaw(x, y):
    e = ((x - 150) / 92) ** 2 + ((y - 215) / 80) ** 2
    mouth = abs(x - 151) < 44 and 214 < y < 244
    nose = abs(x - 151) < 30 and y < 196
    return e < 1 and y > 168 and not mouth and not nose and ((x - 150) / 98) ** 2 + ((y - 200) / 98) ** 2 < 1
stub = stubble(330, in_jaw, (50, 160, 250, 310), 3)
tearL = 'M99 136C93 162 102 190 92 214C86 232 94 252 87 276L97 278C103 254 96 232 102 216C112 190 104 160 109 137Z'
tearR = 'M201 136C207 162 198 190 208 214C214 232 206 252 213 276L203 278C197 254 204 232 198 216C188 190 196 160 191 137Z'
S('chud_face', '0 0 300 320', f'''
<path d="{head}" fill="{CL}"/>
<path d="M238 108C234 52 202 16 150 16C120 16 96 28 82 48C120 30 196 34 214 80C230 120 228 200 214 240C200 270 176 290 150 298C192 298 232 274 244 232C254 196 242 150 238 108Z" fill="{CS}"/>
<path d="M150 16C110 16 82 36 70 70C100 44 140 36 178 42C200 46 216 60 226 74C212 36 184 16 150 16Z" fill="{CS}" opacity=".7"/>
<path d="M78 252C100 280 124 292 150 292C176 292 200 280 222 252C200 272 176 280 150 280C124 280 100 272 78 252Z" fill="{CD}"/>
<path d="M62 120C46 110 36 138 46 156C52 168 62 166 66 160Z" fill="{CS}" stroke="{K}" stroke-width="3"/>
<path d="M238 120C254 110 264 138 254 156C248 168 238 166 234 160Z" fill="{CD}" stroke="{K}" stroke-width="3"/>
<path d="{stub}" stroke="#202840" stroke-width="1.5" opacity=".75" stroke-linecap="round"/>
<g fill="none" stroke="{K}" stroke-linecap="round" stroke-linejoin="round">
<path d="{head}" stroke-width="4.5"/>
<path d="M96 270C120 290 180 290 204 270" stroke-width="3"/>
<path d="M112 22C100 34 96 50 98 60M130 16C120 30 118 44 122 56M150 15C146 28 146 42 150 52M172 17C178 30 180 42 178 54M192 22C202 34 206 46 204 58M84 44C80 56 80 66 84 74" stroke="#1d2233" stroke-width="2"/>
<path d="M136 66Q150 61 164 66M132 56Q150 50 168 56" stroke-width="2"/>
<path d="M82 104Q104 100 132 86M218 104Q196 100 168 86" stroke-width="4.5"/>
<path d="M92 124Q109 114 127 122M173 122Q191 114 208 124" stroke-width="3.5"/>
</g>
<ellipse cx="110" cy="126" rx="5" ry="5.5" fill="{K}"/><ellipse cx="190" cy="126" rx="5" ry="5.5" fill="{K}"/>
<circle cx="112" cy="124" r="1.6" fill="#fff"/><circle cx="192" cy="124" r="1.6" fill="#fff"/>
<path d="M93 131Q110 140 127 130Q110 134 93 131ZM173 130Q190 140 207 131Q190 134 173 130Z" fill="#a9dcff" stroke="{K}" stroke-width="1.5"/>
<path d="M146 132C140 152 126 166 128 180C130 192 146 192 151 186C156 192 172 192 174 180C176 166 162 152 156 132" fill="{CL}" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M156 140C162 154 170 164 170 176" stroke="{CS}" stroke-width="4" fill="none"/>
<ellipse cx="140" cy="182" rx="6" ry="4" fill="{K}"/><ellipse cx="162" cy="182" rx="6" ry="4" fill="{K}"/>
<path d="M108 236Q114 226 122 232Q130 222 138 230Q146 220 154 229Q162 220 170 230Q178 223 186 233Q192 228 196 238" fill="none" stroke="{K}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M126 246Q151 254 176 246" fill="none" stroke="{K}" stroke-width="2" stroke-linecap="round"/>
<path d="{tearL}{tearR}" fill="#a9dcff" stroke="{K}" stroke-width="1.8"/>
<path d="M102 150C100 170 104 186 98 206M198 150C200 170 196 186 202 206" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/>
<g transform="rotate(-7 150 122)" fill="none" stroke="{K}" stroke-linecap="round">
<rect x="78" y="104" width="62" height="38" rx="11" fill="#fff" fill-opacity=".14" stroke-width="2.6"/>
<rect x="160" y="104" width="62" height="38" rx="11" fill="#fff" fill-opacity=".14" stroke-width="2.6"/>
<path d="M140 116Q150 108 160 116M78 114L60 120M222 114L240 120" stroke-width="2.6"/>
<path d="M88 134L104 110M170 134L186 110" stroke="#fff" stroke-width="1.5" opacity=".8"/>
</g>''')

# ---------- CHUD CRY (half body, 420x460) ----------
SH, SS, SD, SHL = '#242b40', '#151a28', '#080a10', '#6d7fae'
arm = 'M14 460C56 436 128 404 166 388C178 382 190 392 188 404C188 412 182 418 172 422C146 440 120 456 104 460Z'
fist = ('M170 402C160 394 158 374 172 370C182 368 192 374 194 384C188 380 180 380 178 386C192 386 198 392 196 398'
        'C190 394 182 396 182 402C192 404 196 410 192 416C184 418 174 412 170 402Z')
S('chud_cry', '0 0 420 460', f'''
<radialGradient id="chudPhoneLight" cx="210" cy="300" r="170" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#cfe6ff" stop-opacity=".4"/><stop offset="1" stop-color="#cfe6ff" stop-opacity="0"/></radialGradient>
<path d="M140 262C104 272 66 290 42 318C20 344 12 400 8 460H412C410 404 402 350 380 322C356 290 316 272 280 262Z" fill="{SH}" stroke="{K}" stroke-width="4.5" stroke-linejoin="round"/>
<path d="M378 320C400 352 408 404 412 460H340C360 420 364 370 352 332ZM8 460C12 400 20 344 42 318C38 360 46 420 68 460Z" fill="{SS}"/>
<path d="M64 344C54 384 50 420 50 446M356 344C366 384 370 420 370 446" stroke="{K}" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M86 296C110 284 140 280 160 286M260 286C280 280 310 284 334 296M110 330C150 350 270 350 310 330M300 300C326 316 340 340 344 370" fill="none" stroke="{SHL}" stroke-width="2.2" stroke-linecap="round"/>
<path d="M120 380C160 396 260 396 300 380C320 400 330 430 330 460H90C90 430 100 400 120 380Z" fill="{SS}" opacity=".6"/>
<path d="M150 440Q210 452 270 440" stroke="{SHL}" stroke-width="2" fill="none"/>
<path d="{arm}" fill="#aab4cc" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="{arm}" fill="#aab4cc" stroke="{K}" stroke-width="3.5" stroke-linejoin="round" transform="matrix(-1 0 0 1 420 0)"/>
<path d="M84 458C110 446 150 428 176 416M336 458C310 446 270 428 244 416" stroke="#6c7898" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/><path d="M60 444C90 426 130 406 160 392M360 444C330 426 290 406 260 392" stroke="#eef4ff" stroke-width="2" fill="none" stroke-linecap="round" opacity=".7"/>
<use href="#chud_face" x="60" y="0" width="300" height="320"/>
<circle cx="210" cy="300" r="170" fill="url(#chudPhoneLight)"/>
<g stroke="{K}" stroke-linejoin="round" transform="rotate(-6 210 374)">
<rect x="176" y="316" width="68" height="114" rx="11" fill="#151a26" stroke-width="3.5"/>
<path d="M186 316H234" stroke="#e8f4ff" stroke-width="3"/>
<rect x="188" y="328" width="18" height="24" rx="6" fill="#0b0e16" stroke-width="2"/>
<path d="M234 330V420" stroke="#3a4660" stroke-width="2"/>
</g>
<g stroke="{K}" stroke-width="3" stroke-linejoin="round" fill="#c9d2e6">
<path d="{fist}"/><path d="{fist}" transform="matrix(-1 0 0 1 422 0)"/>
</g>''')

# ---------- CHUD CLOSEUP (400x400) ----------
S('chud_closeup', '0 0 400 400', f'''
<path d="M120 330C80 340 30 360 0 390V400H400V390C370 360 320 340 280 330Z" fill="{SH}" stroke="{K}" stroke-width="5"/>
<path d="M60 360C90 350 110 350 130 356M340 360C310 350 290 350 270 356" stroke="{SHL}" stroke-width="2.5" fill="none"/>
<use href="#chud_face" x="20" y="-6" width="360" height="384"/>
<path d="M104 340Q99 354 104 358Q110 354 104 340ZM300 346Q295 360 300 364Q306 360 300 346Z" fill="#a9dcff" stroke="{K}" stroke-width="1.5"/>''')

# ---------- PHONE PHOTO (200x360) + crack ----------
S('phone_photo', '0 0 200 360', f'''
<linearGradient id="photoSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb08a"/><stop offset=".6" stop-color="#ff7a8a"/><stop offset="1" stop-color="#5a3a7a"/></linearGradient>
<rect x="4" y="4" width="192" height="352" rx="26" fill="#0d1018" stroke="{K}" stroke-width="5"/>
<rect x="14" y="16" width="172" height="328" rx="16" fill="url(#photoSky)"/>
<circle cx="100" cy="214" r="46" fill="#ffd9a0" opacity=".8"/>
<path d="M14 262Q60 250 100 258T186 254V344H14Z" fill="#3a2650"/>
<g fill="#160c1e">
<circle cx="76" cy="176" r="15"/><path d="M62 172C58 200 52 214 50 230C60 222 64 210 66 196ZM86 170C92 186 92 200 88 214L80 196Z"/>
<path d="M60 196C52 198 48 214 50 240L56 300H64L70 344H82L84 300H96L92 240C92 214 86 196 76 194Z"/>
<circle cx="124" cy="160" r="16"/><path d="M98 190C98 180 110 176 124 176C140 176 150 182 150 194L148 260L142 262L140 344H126L124 280L118 344H104L104 264L98 260Z"/>
<path d="M90 214C100 222 108 222 114 210L112 202C106 212 100 212 94 206Z"/>
</g>
<path d="M100 98C100 88 112 84 118 92C124 84 136 88 136 98C136 110 118 120 118 124C118 120 100 110 100 98Z" fill="#ff2e5a" stroke="#fff" stroke-width="3" stroke-linejoin="round" transform="translate(-18 -4)"/>
<rect x="24" y="26" width="30" height="5" rx="2.5" fill="#fff" opacity=".7"/><rect x="144" y="26" width="32" height="5" rx="2.5" fill="#fff" opacity=".7"/>
<rect x="76" y="10" width="48" height="10" rx="5" fill="#0d1018"/>
<path d="M30 40L80 300" stroke="#fff" stroke-width="10" opacity=".07"/>''')
S('phone_crack', '0 0 200 360', f'''
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M132 120L150 84L162 60M150 84L176 74M132 120L184 128M132 120L168 170L186 196M168 170L150 214L140 260M132 120L110 168L84 196L60 250M110 168L74 150L26 160M132 120L98 92L64 40M98 92L56 96M132 120L124 54L130 20M150 214L186 236M84 196L40 214M60 250L70 330" stroke="#0b0e16" stroke-width="4"/>
<path d="M132 120L150 84L162 60M150 84L176 74M132 120L184 128M132 120L168 170L186 196M168 170L150 214L140 260M132 120L110 168L84 196L60 250M110 168L74 150L26 160M132 120L98 92L64 40M98 92L56 96M132 120L124 54L130 20M150 214L186 236M84 196L40 214M60 250L70 330" stroke="#fff" stroke-width="1.6"/>
<path d="M120 112L142 108L144 132L122 134Z" stroke="#fff" stroke-width="1.2"/>
</g>''')

# ---------- VIALS (viewBox -20 -10 80 120; bottle 0..40 x 2..98) ----------
def vial(i, c1, c2, c3, label):
    S(i, '0 0 80 120', f'''<g transform="translate(20 10)">
<radialGradient id="{i}G"><stop offset="0" stop-color="{c1}" stop-opacity=".55"/><stop offset="1" stop-color="{c1}" stop-opacity="0"/></radialGradient>
<ellipse cx="20" cy="58" rx="40" ry="58" fill="url(#{i}G)"/>
<rect x="9" y="2" width="22" height="14" rx="2" fill="#2a2a33" stroke="{K}" stroke-width="2.5"/>
<path d="M11 6H29M11 10H29" stroke="#55556a" stroke-width="1.2"/>
<path d="M12 16H28V22Q34 24 34 32V90Q34 98 26 98H14Q6 98 6 90V32Q6 24 12 22Z" fill="{c2}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>
<path d="M8 40H32V90Q32 96 26 96H14Q8 96 8 90Z" fill="{c1}"/>
<path d="M24 42V92Q30 92 30 86V42Z" fill="{c3}" opacity=".55"/>
<rect x="6" y="50" width="28" height="26" fill="#f3ecdc" stroke="{K}" stroke-width="1.5"/>
<use href="#glyph_{label}" x="9" y="56" width="22" height="14" fill="{K}"/>
<path d="M11 28V44M11 80V90" stroke="#fff" stroke-width="2.2" stroke-linecap="round" opacity=".85"/></g>''')
vial('vial_test', '#ffb347', '#ffe2a8', '#b86a10', 'test')
vial('vial_tren', '#d8342c', '#ff9a8a', '#6e0d0a', 'tren')

# ---------- DEMON (viewBox 0 -50 600 550) ----------
DB, DS, DR = '#140c22', '#07040c', '#5a40930'[:7]
horn = 'M168 150C130 130 104 96 108 56C110 30 130 10 156 -6C140 22 136 56 150 86C160 106 178 122 198 134Z'
hornl = 'M150 86C136 56 140 22 156 -6M126 92L142 80M114 64L132 58M116 36L134 34M130 14L144 14'
S('demon', '0 0 600 570', f'''<g transform="translate(0 70)">
<linearGradient id="demonFade" x1="0" y1="0" x2="260" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{DS}" stop-opacity="0"/><stop offset=".6" stop-color="{DS}"/><stop offset="1" stop-color="{DB}"/></linearGradient>
<radialGradient id="demonEye"><stop offset="0" stop-color="#e2d0ff" stop-opacity=".9"/><stop offset="1" stop-color="#7a4cff" stop-opacity="0"/></radialGradient>
<radialGradient id="demonAmber" cx="490" cy="320" r="108" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffb347" stop-opacity=".35"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>
<circle cx="490" cy="320" r="108" fill="url(#demonAmber)"/>
<path d="M0 260C30 200 80 124 146 120C180 118 196 160 210 200C236 236 270 240 300 236C330 232 356 228 372 238C394 254 414 296 432 326L436 352C416 330 394 292 366 272C340 262 312 300 286 326C280 360 296 410 318 452L340 470L300 476L274 472C250 430 236 380 226 340C180 330 120 330 60 350C40 356 20 362 0 368Z" fill="url(#demonFade)"/>
<path d="M300 236C330 232 356 228 372 238C394 254 414 296 432 326" fill="none" stroke="{DR}" stroke-width="2.5" stroke-linecap="round"/>
<g fill="{DS}" opacity=".85"><path d="M0 300C30 310 50 300 70 330C40 320 20 330 0 342ZM30 350C50 370 40 400 70 432C40 420 30 390 18 360ZM90 342C80 380 110 400 100 444C122 402 102 380 112 342ZM150 336C140 362 162 390 152 424C174 392 160 362 172 336ZM200 336C196 356 210 374 204 396C220 374 212 354 220 338Z"/></g>
<path d="M276 472L254 486M290 474L282 492M304 476L314 494M318 470L340 480" stroke="{K}" stroke-width="4" stroke-linecap="round"/>
<path d="M274 472L250 488L242 486M290 474L280 494L274 496M304 476L316 496L320 500M318 470L344 484L350 490" fill="none" stroke="{DR}" stroke-width="2" stroke-linecap="round"/>
<path d="M432 326C450 322 470 324 490 330C500 334 504 344 494 348C470 354 450 354 436 352Z" fill="{DB}" stroke="{K}" stroke-width="3"/>
<path d="M494 332C510 320 522 300 524 270C524 262 530 262 532 270C534 300 522 326 504 342ZM494 338C516 334 536 318 546 294C550 288 556 290 554 298C546 322 526 340 500 346ZM492 346C516 348 540 340 556 322C560 318 566 322 562 328C548 346 522 356 494 352ZM450 326C450 306 456 288 466 276C470 272 474 276 472 280C464 294 460 310 462 326Z" fill="{DB}" stroke="{K}" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M524 270L528 250L530 268M546 294L560 280L554 298M556 322L574 316L562 328M466 276L472 258L472 280" fill="#d8ccee" stroke="{K}" stroke-width="1.5" stroke-linejoin="round"/>
<path d="M366 272C394 292 416 330 436 352M436 352C460 354 480 352 494 348M498 344C520 340 540 332 556 320M524 272C526 300 516 322 500 336" fill="none" stroke="#ffb347" stroke-width="2" opacity=".75" stroke-linecap="round"/>
<g transform="translate(205 215) scale(1.3) translate(-205 -200)">
<path d="{horn}" fill="#1c1430" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>
<path d="{horn}" fill="#1c1430" stroke="{K}" stroke-width="3" stroke-linejoin="round" transform="matrix(-1 0 0 1 412 0)"/>
<g fill="none" stroke="{DR}" stroke-width="2"><path d="{hornl}"/><path d="{hornl}" transform="matrix(-1 0 0 1 412 0)"/></g>
<path d="M150 200C145 160 170 128 205 126C240 124 262 150 262 180C262 205 250 225 236 240L222 262C214 272 196 272 188 262L168 240C158 228 152 216 150 200Z" fill="{DB}" stroke="{K}" stroke-width="3.5"/>
<path d="M205 126C240 124 262 150 262 180C262 205 250 225 236 240C250 210 252 170 230 146Z" fill="#22183e"/>
<path d="M160 194C174 184 192 186 202 200M252 194C238 184 220 186 210 200" fill="none" stroke="{DS}" stroke-width="9" stroke-linecap="round"/>
<ellipse cx="186" cy="197" rx="24" ry="15" fill="url(#demonEye)"/><ellipse cx="226" cy="197" rx="24" ry="15" fill="url(#demonEye)"/>
<path d="M166 188Q188 192 202 205Q182 203 166 188ZM246 188Q224 192 210 205Q230 203 246 188Z" fill="#f4eaff"/>
<path d="M188 194L189 203M224 194L223 203" stroke="#2a1050" stroke-width="2.2"/>
<path d="M176 234L186 244L192 236L200 248L206 238L212 248L220 236L226 244L236 232" fill="none" stroke="#8a6ad0" stroke-width="2" stroke-linejoin="round"/>
<path d="M222 262C214 272 196 272 188 262" fill="none" stroke="#ffb347" stroke-width="1.8" opacity=".6"/>
</g></g>''')

# ---------- CHUD HAND (300x200) ----------
HL, HS, HD = '#cfcad6', '#8b8aa6', '#4c4f6e'
hand = ('M300 18C260 40 220 66 190 86C172 80 144 74 124 78C112 80 112 92 122 94C140 96 156 98 166 102'
        'C150 104 134 104 118 106C100 106 78 108 62 116C52 121 54 132 64 132C80 130 98 128 112 130'
        'C96 134 74 140 62 148C54 154 58 164 68 162C84 158 102 152 116 150C102 156 84 164 74 172'
        'C68 178 72 188 82 184C96 178 110 170 122 166C112 174 102 182 98 190C94 198 104 200 110 194'
        'C118 186 128 180 140 176C160 170 184 160 200 150C240 130 270 110 300 94Z')
S('chud_hand', '0 0 300 200', f'''
<path d="{hand}" fill="{HL}"/>
<path d="M300 60C270 80 230 110 200 128C180 140 156 150 132 156C150 160 180 160 200 150C240 130 270 110 300 94Z" fill="{HS}"/>
<path d="M300 76C270 96 236 120 200 140L210 146C240 128 270 110 300 94Z" fill="{HD}"/>
<path d="{hand}" fill="none" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M112 130C126 128 134 126 142 124M116 150C128 146 138 142 148 138M122 166C132 160 140 156 150 152M92 112L94 126M86 142L90 154M96 166L100 176" fill="none" stroke="{K}" stroke-width="2" stroke-linecap="round"/>
<path d="M60 118C56 122 56 128 60 130M60 150C56 154 58 160 62 160M74 174C70 178 72 184 76 184M100 190C96 194 98 198 102 196" fill="none" stroke="#ffb347" stroke-width="2.5" stroke-linecap="round"/>
<path d="M66 120Q70 124 68 128M66 151Q70 154 68 158" fill="none" stroke="{K}" stroke-width="1.5"/>
<path d="M190 86C210 78 250 56 296 30" fill="none" stroke="#fff" stroke-width="1.5" opacity=".6"/>''')

# ---------- CHAD FACE 3/4 (400x440) ----------
FL, FS, FD, RIM, HA = '#efe6dc', '#b9a697', '#6a5850', '#ffb347', '#16110f'
chad_out = ('M168 98C156 118 150 140 148 160C146 172 140 180 136 190C138 198 140 204 138 210'
            'C134 222 130 232 128 242L114 262C112 268 120 272 130 270C138 270 144 272 148 274'
            'C146 282 144 288 142 294C142 298 146 300 148 302C146 306 144 310 146 316'
            'C150 322 152 326 152 332C150 342 154 352 166 358C180 364 198 362 214 356'
            'L292 312C298 306 302 300 304 292L314 250C320 230 330 210 336 180'
            'C344 140 336 92 304 68C270 44 212 48 186 70C178 78 172 88 168 98Z')
hair = ('M152 116C146 72 206 30 280 36C324 42 348 82 346 132C344 154 340 172 334 190L320 196'
        'C314 170 302 150 288 140C262 124 232 118 208 122C188 124 168 122 152 116Z')
S('chad_face', '0 0 400 440', f'''
<path d="M232 350C236 380 238 410 236 440H400V420C376 400 356 380 348 350C340 320 330 290 322 268L304 292L292 312Z" fill="{FL}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>
<path d="M292 312L232 350C234 362 236 372 236 384C270 372 300 346 316 316L322 268L304 292Z" fill="{FD}"/>
<path d="M322 300C304 340 284 390 266 440H300C312 400 326 350 336 320Z" fill="{FS}"/>
<path d="M236 392Q248 402 240 414" fill="none" stroke="{K}" stroke-width="2.2"/>
<path d="M340 300C344 330 352 366 372 392C382 404 392 412 400 418" fill="none" stroke="{RIM}" stroke-width="3.5" stroke-linecap="round"/>
<path d="{chad_out}" fill="{FL}"/>
<path d="M266 196C284 192 300 196 308 206L304 292L292 312L214 356C210 340 208 320 206 302C222 290 230 272 232 256C248 250 262 242 268 232C270 220 268 206 266 196Z" fill="{FS}"/>
<path d="M232 256C226 276 220 292 206 302C210 316 212 336 214 356L240 342C236 322 238 300 246 282C254 270 270 262 300 258L304 250C280 250 254 252 232 256Z" fill="{FD}" opacity=".55"/>
<path d="M164 208C158 230 140 250 120 262L130 270C140 266 148 262 154 266C158 250 166 228 172 210Z" fill="{FS}"/>
<path d="M174 204C186 200 198 202 204 208C196 210 186 212 178 216Z" fill="{FD}" opacity=".6"/>
<path d="M146 318C150 332 160 344 182 348C170 352 158 350 154 344C150 336 148 326 146 318Z" fill="{FS}"/>
<path d="{hair}" fill="{HA}"/>
<linearGradient id="chadFade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HA}"/><stop offset="1" stop-color="{HA}" stop-opacity=".15"/></linearGradient>
<path d="M320 196C314 170 302 150 288 140L274 146C290 162 298 182 300 206L312 204Z" fill="url(#chadFade)"/>
<path d="M190 74C216 56 254 50 286 58M170 98C196 78 236 70 268 76M216 46C240 40 270 42 296 50M300 78C318 92 330 110 334 130" fill="none" stroke="#4a3f38" stroke-width="2.2" stroke-linecap="round"/>
<path d="{hair}" fill="none" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M346 132C344 154 340 172 334 190M304 68C330 84 346 106 346 132" fill="none" stroke="{RIM}" stroke-width="3" stroke-linecap="round"/>
<path d="M304 212C312 198 328 202 328 222C328 242 320 260 308 264C302 264 300 256 300 250Z" fill="{FS}" stroke="{K}" stroke-width="3"/>
<path d="M326 216C328 238 322 254 312 262" fill="none" stroke="{RIM}" stroke-width="2.5"/>
<path d="M308 222C316 224 318 238 312 250" fill="none" stroke="{K}" stroke-width="2"/>
<path d="{chad_out}" fill="none" stroke="{K}" stroke-width="4.2" stroke-linejoin="round"/>
<path d="M176 204C196 196 230 188 266 186L264 193C232 196 206 202 182 211Z" fill="{K}"/>
<path d="M134 192L160 200L158 206L138 200Z" fill="{K}"/>
<path d="M190 182Q192 190 188 198" fill="none" stroke="{FS}" stroke-width="2"/>
<path d="M202 214C212 206 234 205 250 212C240 222 220 224 202 214Z" fill="#fff"/>
<circle cx="224" cy="214" r="8" fill="#7fd8ff" stroke="{K}" stroke-width="1.5"/><circle cx="224" cy="214" r="3.2" fill="{K}"/>
<path d="M198 206H252V211C236 204 214 204 200 214Z" fill="{FL}"/>
<path d="M199 213C212 205 234 204 252 211" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>
<path d="M206 219Q224 226 244 217" fill="none" stroke="{K}" stroke-width="1.4"/>
<circle cx="227" cy="211" r="2" fill="#fff"/>
<path d="M140 212Q148 208 156 212Q150 217 142 215Z" fill="#fff"/><circle cx="149" cy="213" r="2.8" fill="#7fd8ff"/>
<path d="M139 212Q148 207 157 211" fill="none" stroke="{K}" stroke-width="2.6" stroke-linecap="round"/>
<g fill="none" stroke="{K}" stroke-linecap="round" stroke-linejoin="round">
<path d="M166 210C160 230 142 248 122 260" stroke-width="2"/>
<path d="M138 264C144 258 154 260 156 268C152 272 144 272 140 270" stroke-width="2.4"/>
<path d="M148 300Q176 296 208 302" stroke-width="3.4"/>
<path d="M156 314Q174 318 192 312" stroke-width="1.8"/>
<path d="M150 282Q156 288 160 292" stroke-width="1.4"/>
<path d="M160 338Q164 342 162 348" stroke-width="1.6"/>
<path d="M232 256C226 276 220 292 206 302" stroke="{FD}" stroke-width="2.2"/>
<path d="M248 226Q262 232 268 244" stroke="{FD}" stroke-width="1.6"/>
</g>
<path d="M168 236C180 232 196 234 208 238M244 238C256 234 264 230 270 226" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" opacity=".7"/>
<path d="{stubble(130, lambda x, y: (y > 276 and 150 < x < 300 and y < 360 - (x - 160) * 0.4 and not (140 < x < 212 and 292 < y < 318)) , (140, 270, 300, 362), 7, (1.6, 3), (-0.3, 0.3))}" stroke="{FD}" stroke-width="1.2" opacity=".4" stroke-linecap="round"/>''')
S('chad_face_glow', '0 0 400 440', f'''
<radialGradient id="iceGlow"><stop offset="0" stop-color="#effcff"/><stop offset=".25" stop-color="#7fd8ff" stop-opacity=".85"/><stop offset="1" stop-color="#7fd8ff" stop-opacity="0"/></radialGradient>
<use href="#chad_face"/>
<circle cx="224" cy="214" r="34" fill="url(#iceGlow)"/><circle cx="149" cy="213" r="18" fill="url(#iceGlow)"/>
<path d="M186 214L266 211M130 213L168 213" stroke="#effcff" stroke-width="1.6" stroke-linecap="round" opacity=".9"/>''')

# ---------- CHAD HEAD SMALL front (120x140) + lying ----------
hd = 'M60 6C36 6 24 22 24 46C24 64 26 80 29 94L31 98L50 124Q60 130 70 124L89 98L91 94C94 80 96 64 96 46C96 22 84 6 60 6Z'
S('chad_head_base', '0 0 120 140', f'''
<path d="M36 104C36 118 32 130 18 140H102C88 130 84 118 84 104Z" fill="{FL}" stroke="{K}" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M40 112L52 126Q60 130 68 126L80 112L82 126Q60 140 38 126Z" fill="{FD}"/>
<path d="M24 56C18 54 16 64 19 72C21 78 25 79 27 77ZM96 56C102 54 104 64 101 72C99 78 95 79 93 77Z" fill="{FS}" stroke="{K}" stroke-width="2"/>
<path d="{hd}" fill="{FL}"/>
<path d="M28 66C32 80 38 92 46 100L36 104L31 98L29 94C27 84 26 74 28 66ZM92 66C88 80 82 92 74 100L84 104L89 98L91 94C93 84 94 74 92 66Z" fill="{FS}"/>
<path d="M50 124Q60 130 70 124L66 118Q60 121 54 118Z" fill="{FS}"/>
<path d="M60 4C38 4 22 18 23 44C23 50 24 54 25 58C27 46 30 34 38 28C50 24 70 24 82 28C90 34 93 46 95 58C96 54 97 50 97 44C98 18 82 4 60 4Z" fill="{HA}"/>
<path d="M34 16C46 10 64 9 80 14" fill="none" stroke="#4a3f38" stroke-width="1.6"/>
<path d="{hd}" fill="none" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>
<g fill="none" stroke="{K}" stroke-linecap="round"><path d="M58 60C57 72 55 80 55 84M53 87Q60 90 67 87" stroke-width="1.8"/><path d="M49 103Q60 100 71 103" stroke-width="2.4"/><path d="M53 109Q60 111 67 109" stroke-width="1.2"/><path d="M58 122Q60 124 62 122" stroke-width="1"/></g>''')
S('chad_head_small', '0 0 120 140', f'''
<use href="#chad_head_base"/>
<path d="M30 48L54 57L53 61L31 54ZM90 48L66 57L67 61L89 54Z" fill="{K}"/>
<path d="M57 52Q60 56 63 52" fill="none" stroke="{K}" stroke-width="1.4"/>
<path d="M35 64Q43 59 51 64Q43 68 35 64ZM85 64Q77 59 69 64Q77 68 85 64Z" fill="#fff"/>
<circle cx="43" cy="64" r="3.4" fill="#7fd8ff"/><circle cx="77" cy="64" r="3.4" fill="#7fd8ff"/><circle cx="43" cy="64" r="1.3" fill="{K}"/><circle cx="77" cy="64" r="1.3" fill="{K}"/>
<path d="M34 64Q43 58 52 63M86 64Q77 58 68 63" fill="none" stroke="{K}" stroke-width="2.4" stroke-linecap="round"/>''')
S('chad_head_lying', '0 0 120 140', f'''
<use href="#chad_head_base"/>
<path d="M32 52L52 55L52 58L33 56ZM88 52L68 55L68 58L87 56Z" fill="{K}"/>
<path d="M35 64Q43 68 51 64M85 64Q77 68 69 64" fill="none" stroke="{K}" stroke-width="2" stroke-linecap="round"/>''')

# ---------- write ----------
defs = '\n'.join(f'<symbol id="{i}" viewBox="{vb}">{r1(b.strip())}</symbol>' for i, (vb, b) in sym.items())
lib = f'<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute"><defs>\n{defs}\n</defs></svg>\n'
(D / 'lib.svg').write_text(lib)
print('lib chars', len(lib))
for i, (vb, b) in sym.items(): print(f'  {i:18s} {vb:14s} {len(r1(b))}')

# preview: big tiles
tiles = []
for i, (vb, b) in sym.items():
    w, h = map(float, vb.split()[2:])
    bg = '#f3f3f3' if i.startswith(('chad', 'glyph')) else '#1a2238'
    fill = ' fill="#111"' if i.startswith('glyph') else ''
    tiles.append(f'<figure><svg viewBox="{vb}" style="background:{bg}"><use href="#{i}"{fill}/></svg><figcaption>{i}</figcaption></figure>')
html = ('<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0;background:#0b0b0c;color:#ddd;font:14px sans-serif}'
        'main{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:10px}figure{margin:0}'
        'svg{width:100%;height:330px;display:block}figcaption{padding:2px}</style>' + lib + '<main>' + ''.join(tiles) + '</main>')
(D / 'preview.html').write_text(html)
