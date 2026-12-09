"""Christmas decorations for the home office (used by gen_room.py).

Everything here is drawn inside groups with class "xmas". They stay hidden until
script.js sets data-season="christmas" on <html> (1 December to 6 January, or with
?season=christmas in the address), so the room goes back to normal on its own.

    garland()     pine swags with warm fairy lights along the curtain rod, red bows at the rings
    snowflakes()  paper snowflakes stuck on the window glass
    tree()        a fir in a vintage painted style, with presents, in front of the floor lamp (clickable),
                  plus a sprig of holly on the wall clock
    sill()        a plaid runner on the windowsill with pine, twisted taper candles, a bottle-brush tree and trinkets
    stockings()   three knitted stockings on a peg rail on the right wall
    glow()        the lights' and candles' glow, drawn over the night tint so they shine after dark
"""
import math, random

BULBS = []   # (x, y) of every fairy light, filled in as the pieces are drawn; glow() reuses them


def _q(p0, p1, p2, t):
    u = 1 - t
    return (u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0], u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1])


def _f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


# ------------------------------------------------------------------ garland on the curtain rod
def garland():
    rnd = random.Random(12)
    anchors = [556, 672, 780, 888, 1004]
    needles, wire, bulbs, bows = [], [], [], []
    greens = ['#2F6B3F', '#3C7F4A', '#4E9658', '#2A5E38']
    for x0, x1 in zip(anchors, anchors[1:]):
        p0, p1, p2 = (x0, 95), ((x0 + x1) / 2, 140), (x1, 95)
        n = int((x1 - x0) / 3.2)
        for i in range(n + 1):
            t = i / n
            x, y = _q(p0, p1, p2, t)
            for _ in range(3):
                a = rnd.uniform(-70, 70) + (90 if rnd.random() < .5 else -90)
                rx = rnd.uniform(5, 8.5)
                col = rnd.choice(greens)
                needles.append(f'<ellipse cx="{_f(x + rnd.uniform(-2, 2))}" cy="{_f(y + rnd.uniform(-3, 3))}" rx="{_f(rx)}" ry="1.5" '
                               f'transform="rotate({_f(a)} {_f(x)} {_f(y)})" fill="{col}"/>')
        # the light string sags a little lower than the pine
        w0, w1, w2 = (x0, 98), ((x0 + x1) / 2, 150), (x1, 98)
        wire.append(f'M{_f(w0[0])} {_f(w0[1])} Q{_f(w1[0])} {_f(w1[1])} {_f(w2[0])} {_f(w2[1])}')
        for k in range(1, 7):
            bx, by = _q(w0, w1, w2, k / 7)
            BULBS.append((bx, by + 2.4))
            bulbs.append((bx, by + 2.4))
    for x in anchors:
        bows.append(_bow(x, 99, 1))
    lights = ''.join(f'<path d="M{_f(x)} {_f(y - 2.6)} v1.6" stroke="#3C4A3A" stroke-width="1.6"/>'
                     f'<ellipse cx="{_f(x)}" cy="{_f(y)}" rx="1.9" ry="2.6" fill="#F6C65A"/>'
                     f'<ellipse cx="{_f(x - .5)}" cy="{_f(y - .6)}" rx=".7" ry="1" fill="#FFF6D8"/>' for x, y in bulbs)
    return f'''
        <!-- Christmas: pine garland and fairy lights on the curtain rod -->
        <g class="xmas" pointer-events="none">
          <g>{''.join(needles)}</g>
          <path d="{' '.join(wire)}" fill="none" stroke="#3C4A3A" stroke-width=".9" opacity=".8"/>
          <g>{lights}</g>
          {''.join(bows)}
        </g>'''


def _bow(x, y, s=1.0):
    """a small red ribbon bow with two tails"""
    return (f'<g transform="translate({_f(x)} {_f(y)}) scale({s})">'
            '<path d="M-1 1 L-5 13 L-2.4 11.6 L-1.2 14 Z M1 1 L5 13 L2.4 11.6 L1.2 14 Z" fill="#B42A22"/>'
            '<path d="M0 0 C-4 -6 -11 -5 -10 0 C-9 4 -4 3 0 0Z" fill="#D83A2E"/>'
            '<path d="M0 0 C4 -6 11 -5 10 0 C9 4 4 3 0 0Z" fill="#C2302A"/>'
            '<path d="M-8.4 -1.4 C-6 -3.6 -3 -2.4 -1.6 -.6" stroke="#F0786A" stroke-width=".9" fill="none" stroke-linecap="round"/>'
            '<circle r="2.3" fill="#A7251E"/></g>')


# ------------------------------------------------------------------ paper snowflakes on the glass
def _flake(cx, cy, r, rot):
    arms = []
    for k in range(6):
        a = math.radians(rot + k * 60)
        ca, sa = math.cos(a), math.sin(a)
        pt = lambda d, o=0: (cx + ca * d - sa * o, cy + sa * d + ca * o)
        tip = pt(r)
        b1, b1l, b1r = pt(r * .45), pt(r * .7, r * .26), pt(r * .7, -r * .26)
        b2, b2l, b2r = pt(r * .7), pt(r * .9, r * .16), pt(r * .9, -r * .16)
        arms.append(f'M{_f(cx)} {_f(cy)} L{_f(tip[0])} {_f(tip[1])} '
                    f'M{_f(b1[0])} {_f(b1[1])} L{_f(b1l[0])} {_f(b1l[1])} M{_f(b1[0])} {_f(b1[1])} L{_f(b1r[0])} {_f(b1r[1])} '
                    f'M{_f(b2[0])} {_f(b2[1])} L{_f(b2l[0])} {_f(b2l[1])} M{_f(b2[0])} {_f(b2[1])} L{_f(b2r[0])} {_f(b2r[1])}')
    return (f'<path d="{" ".join(arms)}" stroke="#FFFFFF" stroke-width="{_f(max(1.3, r * .13))}" stroke-linecap="round" fill="none"/>'
            f'<circle cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(r * .16)}" fill="#FFFFFF"/>')


def snowflakes():
    flakes = [(654, 148, 14, 8), (904, 150, 12, 20), (906, 382, 15, 0), (660, 384, 11, 14), (744, 296, 8, 30)]
    return f'''
        <!-- Christmas: paper snowflakes on the window -->
        <g class="xmas" pointer-events="none" opacity=".92" filter="url(#etch)">{''.join(_flake(*f) for f in flakes)}</g>'''


# ------------------------------------------------------------------ the tree, presents and the holly on the clock
# A fir in a vintage, hand-painted style: feathery branches, a red felt star, wooden-bead garlands,
# little bunting flags, wooden stars, painted baubles, bows and a pinecone, with wrapped presents below.
RED, RED_D, CREAM, GOLD, WOOD, TWINE = '#B8352B', '#8E241D', '#F3E7CF', '#D4A845', '#E8D3AA', '#C9A877'
CX, TOP, BASE = 52, 470, 772     # the tree's middle, where the branches start and end (before PLACE)


def _star(cx, cy, r, inner=.45):
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        rr = r if k % 2 == 0 else r * inner
        pts.append(f'{_f(cx + rr * math.cos(a))} {_f(cy + rr * math.sin(a))}')
    return 'M' + ' L'.join(pts) + 'Z'


def _half(y):
    """how far the branches reach either side of the middle at height y"""
    k = max(0.0, min(1.0, (y - TOP) / (BASE - TOP)))
    return 8 + 86 * k ** .85


def _branches():
    """fronds of needles, back to front; the left side catches the light"""
    rnd = random.Random(21)
    # dark underlay so no wall shows between the fronds
    under = []
    for r in range(10):
        y = TOP + 6 + r * (BASE - TOP - 6) / 9
        hw = _half(y + 16) * .92
        under.append(f'M{_f(CX)} {_f(y - 30)} L{_f(CX + hw)} {_f(y + 16)} Q{_f(CX)} {_f(y + 26)} {_f(CX - hw)} {_f(y + 16)}Z')
    shades = {  # colour: segments; back fronds dark, front fronds light, lit side lighter
        'back': ['#21452B', '#2A5534'], 'mid': ['#356B41', '#2E5E39'], 'front': ['#4F8A55', '#3E7647'], 'tip': ['#7FB27A', '#5E9A62'],
    }
    paths = {c: [] for v in shades.values() for c in v}
    stems = []
    rows = 13
    for layer in ('back', 'mid', 'front'):
        for r in range(rows):
            y = TOP + 4 + r * (BASE - TOP - 10) / (rows - 1) + (6 if layer == 'mid' else 12 if layer == 'front' else 0)
            hw = _half(y)
            n = (4 + r // 2) if layer == 'back' else (3 + r // 2) if layer == 'mid' else (2 + r // 3)
            for i in range(n):
                side = -1 if i % 2 == 0 else 1
                reach = hw * (rnd.uniform(.75, 1.08) if layer == 'back' else rnd.uniform(.45, .95) if layer == 'mid' else rnd.uniform(.25, .7))
                bx = CX + side * rnd.uniform(0, hw * .12)
                by = y + rnd.uniform(-3, 3)
                tx, ty = bx + side * reach, by + reach * rnd.uniform(.28, .42) + rnd.uniform(0, 4)
                mx, my = (bx + tx) / 2, (by + ty) / 2 - reach * .1
                lit = side < 0
                col = shades[layer][0 if lit else 1]
                if layer == 'back': col = shades['back'][1 if lit else 0]
                stems.append(f'M{_f(bx)} {_f(by)} Q{_f(mx)} {_f(my)} {_f(tx)} {_f(ty)}')
                steps = max(4, int(reach / 3.5))
                for k in range(1, steps + 1):
                    t = k / steps
                    px, py = _q((bx, by), (mx, my), (tx, ty), t)
                    qx, qy = _q((bx, by), (mx, my), (tx, ty), min(1, t + .02))
                    ang = math.atan2(qy - py, qx - px)
                    ln = (8.5 - 4 * t) * rnd.uniform(.8, 1.15)
                    c = shades['tip'][0 if lit else 1] if (t > .78 and layer != 'back') else col
                    for s in (-1, 1):
                        a = ang + s * math.radians(38) + math.radians(8)  # needles sweep forward and droop a touch
                        paths[c].append(f'M{_f(px)} {_f(py)}l{_f(math.cos(a) * ln)} {_f(math.sin(a) * ln)}')
    out = [f'<path d="{" ".join(under)}" fill="#244B2E"/>',
           f'<path d="{" ".join(stems)}" fill="none" stroke="#3A4A2A" stroke-width="1" opacity=".55"/>']
    for layer in ('back', 'mid', 'front', 'tip'):
        for c in shades[layer]:
            if paths[c]:
                out.append(f'<path d="{"".join(paths[c])}" stroke="{c}" stroke-width="1.7" stroke-linecap="round" fill="none"/>')
    return ''.join(out)


def _beads(p0, p1, p2, gap=3.7):
    out, n = [], int(math.dist(p0, p2) / gap) + 2
    for k in range(n + 1):
        x, y = _q(p0, p1, p2, k / n)
        red = k % 3 == 1
        out.append(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{2.3 if red else 2.1}" fill="{RED if red else CREAM}"/>'
                   f'<circle cx="{_f(x - .7)}" cy="{_f(y - .7)}" r=".7" fill="#fff" opacity=".6"/>')
    return ''.join(out)


def _bunting(p0, p1, p2, flags):
    out = [f'<path d="M{_f(p0[0])} {_f(p0[1])} Q{_f(p1[0])} {_f(p1[1])} {_f(p2[0])} {_f(p2[1])}" fill="none" stroke="#8B6B4A" stroke-width=".7"/>']
    for k in range(flags):
        a, b = _q(p0, p1, p2, (k + .1) / flags), _q(p0, p1, p2, (k + .9) / flags)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        out.append(f'<path d="M{_f(a[0])} {_f(a[1])} L{_f(b[0])} {_f(b[1])} L{_f(mx)} {_f(my + 8)}Z" fill="{RED if k % 2 else CREAM}"/>'
                   f'<path d="M{_f(mx)} {_f(my)} L{_f(b[0])} {_f(b[1])} L{_f(mx)} {_f(my + 8)}Z" fill="#000" opacity=".1"/>')
    return ''.join(out)


def _bauble(x, y, r, kind):
    base = {'red': RED, 'redpat': RED, 'ribbed': RED, 'stripe': CREAM, 'trees': CREAM, 'gold': GOLD}[kind]
    o = [f'<path d="M{_f(x)} {_f(y - r - 2.6)} v-3" stroke="{TWINE}" stroke-width=".8"/>',
         f'<rect x="{_f(x - r * .28)}" y="{_f(y - r - 2.6)}" width="{_f(r * .56)}" height="3" rx=".6" fill="#C9A04A"/>',
         f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r)}" fill="{base}"/>']
    if kind == 'redpat':
        w = r * .82
        o.append(f'<path d="M{_f(x - w)} {_f(y - r * .42)} H{_f(x + w)} M{_f(x - w)} {_f(y + r * .42)} H{_f(x + w)}" stroke="{CREAM}" stroke-width=".9" stroke-dasharray="1.2 1.4"/>'
                 f'<path d="M{_f(x - r * .45)} {_f(y)} h{_f(r * .9)} M{_f(x)} {_f(y - r * .28)} v{_f(r * .56)} M{_f(x - r * .3)} {_f(y - r * .2)} l{_f(r * .6)} {_f(r * .4)} M{_f(x + r * .3)} {_f(y - r * .2)} l{_f(-r * .6)} {_f(r * .4)}" stroke="{CREAM}" stroke-width=".8" stroke-linecap="round"/>')
    elif kind in ('ribbed', 'stripe'):
        c = RED_D if kind == 'ribbed' else RED
        o.append(f'<path d="M{_f(x)} {_f(y - r)} V{_f(y + r)}" stroke="{c}" stroke-width=".9"/>'
                 + ''.join(f'<ellipse cx="{_f(x)}" cy="{_f(y)}" rx="{_f(r * k)}" ry="{_f(r)}" fill="none" stroke="{c}" stroke-width=".9"/>' for k in (.4, .75)))
    elif kind == 'trees':
        o.append(''.join(f'<path d="M{_f(x + dx)} {_f(y - r * .36)} l{_f(r * .2)} {_f(r * .62)} h{_f(-r * .4)}Z" fill="#3E7647"/>' for dx in (-r * .55, 0, r * .55))
                 + f'<path d="M{_f(x - r * .8)} {_f(y - r * .52)} H{_f(x + r * .8)} M{_f(x - r * .8)} {_f(y + r * .5)} H{_f(x + r * .8)}" stroke="{RED}" stroke-width=".9" stroke-dasharray="1 1.4"/>')
    o.append(f'<path d="M{_f(x + r * .15)} {_f(y - r)} A{_f(r)} {_f(r)} 0 0 1 {_f(x + r * .15)} {_f(y + r)} A{_f(r * .72)} {_f(r)} 0 0 0 {_f(x + r * .15)} {_f(y - r)}Z" fill="#000" opacity=".16"/>'
             f'<circle cx="{_f(x - r * .4)}" cy="{_f(y - r * .4)}" r="{_f(r * .26)}" fill="#fff" opacity=".65"/>')
    return ''.join(o)


def _wood_star(x, y, r):
    return (f'<path d="M{_f(x)} {_f(y - r - 4)} v4" stroke="{TWINE}" stroke-width=".8"/>'
            f'<path d="{_star(x, y, r, .5)}" fill="{WOOD}" stroke="{WOOD}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="{_star(x + r * .08, y + r * .06, r, .5)}" fill="#000" opacity=".08" clip-path="none"/>'
            f'<path d="{_star(x, y, r * .62, .5)}" fill="none" stroke="#C7A877" stroke-width=".6" stroke-dasharray="1 1"/>')


def _pinecone(x, y):
    scales = ''.join(f'<path d="M{_f(x - w)} {_f(y + dy)} Q{_f(x)} {_f(y + dy + 3.4)} {_f(x + w)} {_f(y + dy)}" stroke="#4E2F1A" stroke-width=".9" fill="none"/>'
                     f'<path d="M{_f(x - w * .6)} {_f(y + dy + 1.4)} h1.4 M{_f(x + w * .4)} {_f(y + dy + 1.4)} h1.4" stroke="#F6F0E6" stroke-width="1" stroke-linecap="round"/>'
                     for dy, w in [(-4, 4.4), (0, 5.4), (4, 5.2), (8, 4)])
    return (f'<path d="M{_f(x)} {_f(y - 8)} C{_f(x + 7)} {_f(y - 7)} {_f(x + 7)} {_f(y + 8)} {_f(x)} {_f(y + 13)} C{_f(x - 7)} {_f(y + 8)} {_f(x - 7)} {_f(y - 7)} {_f(x)} {_f(y - 8)}Z" fill="#7A4E2E"/>'
            + scales + _bow(x, y - 9, .55))


def _felt_star(x, y, r):
    flake = ''.join(f'M{_f(x)} {_f(y)} l{_f(math.cos(math.radians(a)) * r * .42)} {_f(math.sin(math.radians(a)) * r * .42)} ' for a in range(-90, 270, 60))
    return (f'<path d="{_star(x, y, r, .48)}" fill="url(#gXmasFelt)" stroke="url(#gXmasFelt)" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="{_star(x, y, r * .86, .48)}" fill="none" stroke="{CREAM}" stroke-width=".8" stroke-dasharray="1.4 1.3" stroke-linejoin="round"/>'
            f'<path d="{flake}" stroke="{CREAM}" stroke-width="1" stroke-linecap="round"/><circle cx="{_f(x)}" cy="{_f(y)}" r="1.2" fill="{CREAM}"/>')


def _box(x0, x1, y1, h, body, side, top, pattern='', ribbon=RED, twine=False, bow=True, sprig=False):
    """a wrapped present seen a little from above, with its right-hand side showing"""
    y0, dx, dy = y1 - h, 6, -7
    mid = (x0 + x1) / 2
    band = TWINE if twine else ribbon
    bw = 1.6 if twine else 4.6
    o = [f'<path d="M{_f(x1)} {_f(y0)} L{_f(x1 + dx)} {_f(y0 + dy)} V{_f(y1 + dy)} L{_f(x1)} {_f(y1)}Z" fill="{side}"/>',
         f'<rect x="{_f(x0)}" y="{_f(y0)}" width="{_f(x1 - x0)}" height="{_f(h)}" fill="{body}"/>',
         f'<path d="M{_f(x0)} {_f(y0)} L{_f(x1)} {_f(y0)} L{_f(x1 + dx)} {_f(y0 + dy)} L{_f(x0 + dx)} {_f(y0 + dy)}Z" fill="{top}"/>']
    if pattern == 'vine':
        rnd = random.Random(int(x0 * 7))
        for _ in range(9):
            px, py = rnd.uniform(x0 + 3, x1 - 3), rnd.uniform(y0 + 3, y1 - 4)
            o.append(f'<path d="M{_f(px)} {_f(py + 4)} q1 -3 0 -6 M{_f(px)} {_f(py + 1)} l-2 -1.4 M{_f(px)} {_f(py - 1)} l2 -1.4" stroke="#4E8A55" stroke-width=".8" fill="none" stroke-linecap="round"/>'
                     f'<circle cx="{_f(px + 1.6)}" cy="{_f(py + 3)}" r=".8" fill="{RED}"/>')
    elif pattern == 'dots':
        rnd = random.Random(int(x0 * 11))
        o.append(''.join(f'<circle cx="{_f(rnd.uniform(x0 + 2, x1 - 2))}" cy="{_f(rnd.uniform(y0 + 2, y1 - 2))}" r=".9" fill="#FFF8EC" opacity=".85"/>' for _ in range(22)))
    elif pattern == 'stripes':
        o.append(f'<path d="{" ".join(f"M{_f(x)} {_f(y0)} V{_f(y1)}" for x in range(int(x0) + 4, int(x1), 5))}" stroke="#F0D9C6" stroke-width=".8" opacity=".8"/>')
    elif pattern == 'trees':
        o.append(''.join(f'<path d="M{_f(x)} {_f(y)} l2.4 5 h-4.8Z" fill="#CFE0C4" opacity=".85"/>' for x in range(int(x0) + 5, int(x1) - 2, 7) for y in range(int(y0) + 4, int(y1) - 5, 8)))
    # ribbon or twine, both ways round
    o.append(f'<rect x="{_f(mid - bw / 2)}" y="{_f(y0)}" width="{_f(bw)}" height="{_f(h)}" fill="{band}"/>'
             f'<path d="M{_f(mid - bw / 2)} {_f(y0)} h{_f(bw)} l{dx} {dy} h{_f(-bw)}Z" fill="{band}"/>'
             f'<rect x="{_f(x0)}" y="{_f(y0 + h * .48 - bw / 2)}" width="{_f(x1 - x0)}" height="{_f(bw)}" fill="{band}"/>'
             f'<path d="M{_f(x1)} {_f(y0 + h * .48)} l{dx} {dy}" stroke="{band}" stroke-width="{_f(bw)}"/>')
    if sprig:
        sx, sy = mid + dx / 2, y0 + dy / 2
        o.append(f'<path d="M{_f(sx)} {_f(sy)} l9 -5 M{_f(sx + 3)} {_f(sy - 1.6)} l1 -4 M{_f(sx + 3)} {_f(sy - 1.6)} l3 1.4 M{_f(sx + 6)} {_f(sy - 3.4)} l1 -4 M{_f(sx + 6)} {_f(sy - 3.4)} l3 1.4" stroke="#3E7647" stroke-width="1.3" stroke-linecap="round"/>')
    if bow and not twine:
        o.append(_bow(mid + dx / 2, y0 + dy / 2, .9))
    elif twine:
        bx, by = mid + dx / 2, y0 + dy / 2
        o.append(f'<path d="M{_f(bx)} {_f(by)} c-3 -5 -8 -4 -7 0 c1 2 4 1 7 0 c3 -5 8 -4 7 0 c-1 2 -4 1 -7 0 l-3 6 M{_f(bx)} {_f(by)} l3 6" stroke="{TWINE}" stroke-width="1" fill="none" stroke-linecap="round"/>')
    return ''.join(o)


def _charm(kind):
    """a little tufted motif sitting on the rug's white scalloped line, drawn upright around 0,0"""
    if kind == 'apple':
        return ('<circle cx="-2.6" r="4.4" fill="#F3E7CF"/><circle cx="2.6" r="4.4" fill="#F3E7CF"/>'
                '<ellipse cy="-.4" rx="3" ry="3.2" fill="#E5D2B0"/><circle cx="-1" cy="-.6" r=".8" fill="#7A3A22"/><circle cx="1" cy="-.6" r=".8" fill="#7A3A22"/>'
                '<path d="M0 -4.4 l1 -2.6" stroke="#6B4A2A" stroke-width="1"/><path d="M1 -6 q3 -2 4 1 q-3 1 -4 -1Z" fill="#5C8A45"/>')
    if kind == 'mitten':
        return ('<path d="M-4 5 V-2 Q-4 -6 0 -6 Q4 -6 4 -2 V1 L6 -1 Q8 0 6 3 L4 5Z" fill="#7FA35A"/>'
                '<rect x="-4.6" y="4" width="9.2" height="3" rx="1.2" fill="#F3E7CF"/><path d="M-2 -2 h4" stroke="#F3E7CF" stroke-width=".9"/>')
    if kind == 'bell':
        return ('<path d="M-5 4 Q-5 -5 0 -5 Q5 -5 5 4 Z" fill="#E9C94E"/><rect x="-6" y="3.4" width="12" height="2" rx="1" fill="#D2AE38"/>'
                '<circle cy="6.2" r="1.4" fill="#C79A2E"/><path d="M-1 -5 c-4 -4 -7 0 -4 1 M1 -5 c4 -4 7 0 4 1" stroke="#5C8A45" stroke-width="1.6" fill="none"/>')
    if kind == 'ginger':
        return ('<path d="M0 -6 L5.6 4.6 H-5.6Z" fill="#C98A4E"/><path d="M-3.6 2 h7.2 M-2 -1.6 h4" stroke="#F3E7CF" stroke-width=".9" stroke-dasharray="1 .9"/>'
                '<circle cx="-1.6" cy=".4" r=".7" fill="#C8463A"/><circle cx="1.8" cy="-.4" r=".7" fill="#5C8A45"/>')
    if kind == 'snowman':
        return ('<circle cy="2" r="4.6" fill="#FBF6EC"/><circle cy="-4" r="3.2" fill="#FBF6EC"/>'
                '<path d="M-3.4 -6.2 h6.8 v-1.6 h-6.8Z" fill="#C8463A"/><circle cx="-1" cy="-4.2" r=".5" fill="#3A2A22"/><circle cx="1" cy="-4.2" r=".5" fill="#3A2A22"/>'
                '<path d="M-3 -1.4 h6" stroke="#C8463A" stroke-width="1.2"/>')
    # a little red cup with a cream rim, for cocoa
    return ('<path d="M-4.6 -3 H4.6 L3.6 5 H-3.6Z" fill="#D8423A"/><rect x="-5" y="-4.4" width="10" height="2" rx="1" fill="#F3E7CF"/>'
            '<path d="M4.4 -1.4 q3 0 2.4 2.6 q-.6 2 -3 1.4" stroke="#F3E7CF" stroke-width="1.1" fill="none"/>')


def _snowflake(s=1.0):
    arms = ' '.join(f'M0 0 L{_f(math.cos(math.radians(a)) * 4 * s)} {_f(math.sin(math.radians(a)) * 4 * s)}' for a in range(0, 360, 60))
    return f'<path d="{arms}" stroke="#FBF6EC" stroke-width="{_f(.9 * s)}" stroke-linecap="round"/>'


def rug():
    """a round red Christmas rug under the tree: a red tartan middle inside a white scalloped
    line dotted with little tufted charms, and snowflakes around the edge. It's drawn as a flat
    circle, then squashed into the floor's perspective."""
    rnd = random.Random(12)
    cx, cy, R, ry = _place(54, 826)[0], 833, 146, 32
    k = ry / R
    up = 1 / k * .6                                     # charms and flakes get un-squashed a bit, so they still read
    scal = lambda r0, a, n=180: 'M' + ' L'.join(
        f'{_f(math.cos(t) * (r0 + a * math.cos(8 * t)))} {_f(math.sin(t) * (r0 + a * math.cos(8 * t)))}'
        for t in (i * 2 * math.pi / n for i in range(n))) + 'Z'
    edge = scal(100, 8)
    o = [f'<ellipse cx="{_f(cx + 4)}" cy="{_f(cy + 6)}" rx="{R + 8}" ry="{ry + 4}" fill="#4E3320" opacity=".2" filter="url(#soft)"/>',
         f'<ellipse cx="{_f(cx)}" cy="{_f(cy + 3)}" rx="{R}" ry="{ry}" fill="#7E1A1C"/>',
         f'<g transform="translate({_f(cx)} {cy}) scale(1 {_f(k)})">',
         f'<circle r="{R}" fill="#C42A2C"/><circle r="{R - 2}" fill="none" stroke="#A92023" stroke-width="3"/>',
         f'<clipPath id="xRugIn"><path d="{edge}"/></clipPath>',
         '<g clip-path="url(#xRugIn)">', f'<rect x="-{R}" y="-{R}" width="{2 * R}" height="{2 * R}" fill="#AE2027"/>']
    # tartan: darker red bands both ways (they darken where they cross), then thin green and brown lines
    for v in range(-R, R, 30):
        o.append(f'<rect x="{v}" y="-{R}" width="13" height="{2 * R}" fill="#6E1016" opacity=".38"/>'
                 f'<rect x="-{R}" y="{v}" width="{2 * R}" height="13" fill="#6E1016" opacity=".38"/>')
    lines = ' '.join(f'M{v + 20} -{R} V{R} M-{R} {v + 20} H{R}' for v in range(-R, R, 30))
    brown = ' '.join(f'M{v + 6.5} -{R} V{R} M-{R} {v + 6.5} H{R}' for v in range(-R, R, 30))
    o.append(f'<path d="{lines}" stroke="#4F6A3A" stroke-width="2.2" opacity=".9"/><path d="{brown}" stroke="#7A3A22" stroke-width="1" opacity=".55"/>')
    for _ in range(34):                                  # falling-snow dots
        a, r = rnd.uniform(0, 2 * math.pi), 92 * math.sqrt(rnd.random())
        o.append(f'<circle cx="{_f(math.cos(a) * r)}" cy="{_f(math.sin(a) * r)}" r="1.6" fill="#FBF6EC"/>')
    o.append('</g>')
    o.append(f'<path d="{edge}" fill="none" stroke="#FBF6EC" stroke-width="9" stroke-linejoin="round"/>')
    # tufted pile: a fine speckle of lighter and darker loops over the whole rug
    for _ in range(260):
        a, r = rnd.uniform(0, 2 * math.pi), (R - 3) * math.sqrt(rnd.random())
        o.append(f'<circle cx="{_f(math.cos(a) * r)}" cy="{_f(math.sin(a) * r)}" r="1.3" fill="{rnd.choice(("#E0454A", "#7E1418"))}" opacity=".35"/>')
    o.append('</g>')
    # snowflakes around the red band, and the charms on the scalloped line's outer bumps
    def at(r, t):
        return cx + math.cos(t) * r, cy + math.sin(t) * r * k
    for i in range(16):
        t = (i + .5) * 2 * math.pi / 16
        x, y = at(124, t)
        o.append(f'<g transform="translate({_f(x)} {_f(y)}) scale(1 {_f(k * up)})">{_snowflake(1.1)}</g>')
    kinds = ['ginger', 'bell', 'mitten', 'apple', 'cup', 'snowman', 'apple', 'cup']
    for i, kind in enumerate(kinds):
        t = i * 2 * math.pi / 8 + math.pi / 2
        x, y = at(108, t)
        o.append(f'<g transform="translate({_f(x)} {_f(y)}) scale(1.5 {_f(1.5 * k * up)})">{_charm(kind)}</g>')
    o.append(f'<ellipse cx="{_f(cx + 34)}" cy="{_f(cy - 5)}" rx="{_f(R * .55)}" ry="{_f(ry * .4)}" fill="#FFE9D6" opacity=".12" filter="url(#soft)"/>')
    return ('\n        <!-- Christmas: a round red tartan rug under the tree -->\n'
            f'        <g class="xmas" pointer-events="none">{"".join(o)}</g>')


# the tree is drawn around x=52 on the floor line y=818, then moved and grown: it stands about as
# tall as the monstera, left of the floor lamp and clear of the bookshelf (on phones, script.js
# lets the room pan a little further left while it's up, so all of it shows)
PLACE = (30, 1.1, 818)
def _place(x, y):
    return (PLACE[0] + (x - 52) * PLACE[1], PLACE[2] + (y - PLACE[2]) * PLACE[1])


def tree():
    rnd = random.Random(9)
    # a few warm fairy lights tucked among the branches (they glow after dark)
    bulbs = []
    while len(bulbs) < 18:
        y = rnd.uniform(TOP + 30, BASE - 14)
        x = CX + _half(y) * rnd.uniform(-.82, .82)
        if all(math.dist((x, y), b) > 16 for b in bulbs):
            bulbs.append((x, y))
    BULBS.extend(_place(x, y) for x, y in bulbs)
    lights = ''.join(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="1.9" fill="#F6C65A"/><circle cx="{_f(x - .5)}" cy="{_f(y - .5)}" r=".7" fill="#FFF6D8"/>' for x, y in bulbs)
    garlands = (_beads((40, 512), (56, 526), (72, 540)) + _beads((98, 596), (58, 618), (12, 638)) + _beads((0, 718), (54, 742), (110, 704)))
    bunting = _bunting((36, 556), (66, 574), (100, 576), 5) + _bunting((18, 668), (58, 690), (104, 684), 7)
    baubles = ''.join(_bauble(*b) for b in [
        (30, 532, 5.5, 'red'), (88, 548, 4.6, 'gold'), (58, 600, 9, 'redpat'), (22, 586, 5, 'gold'), (94, 640, 7.6, 'ribbed'),
        (12, 656, 7.6, 'stripe'), (82, 708, 8.6, 'trees'), (6, 742, 5.6, 'gold'), (106, 744, 7.4, 'redpat'), (98, 670, 5, 'gold')])
    stars = _wood_star(74, 528, 6.4) + _wood_star(30, 694, 7.6) + _wood_star(84, 756, 6.8)
    bows = _bow(4, 624, .55) + _bow(-6, 732, .55) + _bow(68, 648, .6)
    holly = _holly(1084, 122)
    return f'''
        <!-- Christmas: holly on the clock -->
        <g class="xmas" pointer-events="none">{holly}</g>
        <!-- Christmas: a fir with presents, in front of the floor lamp -->
        <g class="obj lift xmas" id="o-tree" data-id="tree" tabindex="0" role="button" aria-label="Christmas tree: switch on the twinkle">
          <g transform="translate({PLACE[0]} {PLACE[2]}) scale({PLACE[1]}) translate(-52 -{PLACE[2]})">
          <ellipse cx="56" cy="822" rx="96" ry="9" fill="#4E3320" opacity=".2" filter="url(#edge1)"/>
          <rect x="47" y="760" width="10" height="40" fill="#6C4329"/>
          {_branches()}
          <g class="xmas-bulbs">{lights}</g>
          {garlands}{bunting}{baubles}{stars}{bows}{_pinecone(66, 668)}
          {_felt_star(CX, 458, 15)}
          {_box(16, 72, 806, 48, '#C9A06A', '#A9824F', '#DDB983', 'dots', sprig=True)}
          {_box(-18, 34, 828, 40, '#F1E6CF', '#D6C6A8', '#FBF4E4', 'vine')}
          {_box(48, 98, 828, 50, '#B8352B', '#8E241D', '#CF4A3E', 'stripes', twine=True, sprig=True)}
          {_box(98, 128, 830, 26, '#4C7C50', '#355E3A', '#6A9A6C', 'trees', twine=True)}
          </g>
        </g>'''


def _holly(x, y):
    leaf = 'M0 0 C3 -2 4 -5 7 -5 C7 -3 9 -2 11 -3 C11 -1 13 0 15 0 C13 0 11 1 11 3 C9 2 7 3 7 5 C4 5 3 2 0 0Z'
    return (f'<g transform="translate({x} {y})">'
            f'<path d="{leaf}" transform="rotate(-160) scale(1.25)" fill="#2F6B3F"/>'
            f'<path d="{leaf}" transform="rotate(-20) scale(1.25)" fill="#3C7F4A"/>'
            f'<path d="{leaf}" transform="rotate(-95) scale(1.05)" fill="#4E9658"/>'
            '<path d="M0 0 L-14 -4.6 M0 0 L14 -4.6" stroke="#9CCB8C" stroke-width=".7" opacity=".6"/>'
            '<circle cx="-3" cy="2" r="3.4" fill="#D83A2E"/><circle cx="3.2" cy="2.4" r="3.4" fill="#C2302A"/><circle cx="0" cy="-2.6" r="3.4" fill="#E2483B"/>'
            '<circle cx="-1" cy="-3.8" r="1" fill="#fff" opacity=".7"/><circle cx="-4" cy=".9" r=".9" fill="#fff" opacity=".6"/></g>')


# ------------------------------------------------------------------ the windowsill: plaid runner, pine, candles and trinkets
# The sill is the room's mantel: x 598..962 at y 420 (the curtains cover the ends, so x ~660..900 shows),
# and the monitor stands in front from y 468 down. Everything sits on y = 420.
SILL = 420
FLAMES = [(718, 344), (792, 330)]   # tips of the two taper candles; glow() adds their halo
LANTERN = (878, 408)


def _shadow(x, rx):
    return f'<ellipse cx="{_f(x)}" cy="{SILL}" rx="{_f(rx)}" ry="1.5" fill="#000" opacity=".18"/>'


def _taper(x, top):
    """a slim black candlestick holding a twisted black taper, lit"""
    cup = 403
    hold = (f'{_shadow(x, 6.5)}'
            f'<path d="M{x - 5.6} {SILL} Q{x} {SILL - 3.4} {x + 5.6} {SILL}Z" fill="#1E1E23"/>'
            f'<path d="M{x - 1.5} {SILL - 2} V{cup + 2} H{x + 1.5} V{SILL - 2}Z" fill="#1E1E23"/>'
            f'<ellipse cx="{x}" cy="411" rx="2.6" ry="1.6" fill="#26262C"/>'
            f'<path d="M{x - 4.6} {cup} H{x + 4.6} L{x + 3} {cup + 2.6} H{x - 3}Z" fill="#26262C"/>'
            f'<path d="M{x - .9} {SILL - 2.4} V{cup + 2.4}" stroke="#55555E" stroke-width=".6"/>')
    # the twist: the outline bulges side to side and light catches on slanted ridges
    left, right = [], []
    y = cup
    k = 0
    while y > top + 2:
        o = .55 if k % 2 else -.55
        left.append(f'L{_f(x - 2.3 + o)} {_f(y)}')
        right.append(f'L{_f(x + 2.3 + o)} {_f(y)}')
        y -= 1.7
        k += 1
    body = (f'M{x - 2.3} {cup} ' + ' '.join(left) + f' Q{x} {top - 1} {_f(x + 2.3)} {_f(y + 1.7)} '
            + ' '.join(reversed(right)) + f' L{x + 2.3} {cup}Z')
    ridges = ' '.join(f'M{_f(x - 2)} {_f(yy)} L{_f(x + 2)} {_f(yy - 2.6)}' for yy in [cup - 1.5 - 3.4 * i for i in range(int((cup - top - 5) / 3.4))])
    flame = (f'<path d="M{x} {top} v-2.4" stroke="#2A2422" stroke-width=".7"/>'
             f'<g class="xmas-flame"><path d="M{x} {top - 1.6} C{x - 2.7} {top - 3.2} {x - 2.4} {top - 7.4} {x} {top - 12} '
             f'C{x + 2.4} {top - 7.4} {x + 2.7} {top - 3.2} {x} {top - 1.6}Z" fill="#FFC24F"/>'
             f'<path d="M{x} {top - 2.2} C{x - 1.3} {top - 3.4} {x - 1.2} {top - 5.8} {x} {top - 8.2} '
             f'C{x + 1.2} {top - 5.8} {x + 1.3} {top - 3.4} {x} {top - 2.2}Z" fill="#FFF5D6"/></g>')
    return (hold + f'<path d="{body}" fill="#1C1C21"/>'
            f'<path d="{ridges}" stroke="#5A5A64" stroke-width=".8" stroke-linecap="round"/>' + flame)


def _santa_stick(x):
    """a chunky turned black candlestick with a little Santa candle on top"""
    return (f'{_shadow(x, 8)}'
            f'<path d="M{x - 7} {SILL} Q{x - 7} {SILL - 3.6} {x - 3} {SILL - 4} Q{x - 2} 412 {x - 4.6} 408 Q{x - 6} 404 {x - 3} 402 '
            f'H{x + 3} Q{x + 6} 404 {x + 4.6} 408 Q{x + 2} 412 {x + 3} {SILL - 4} Q{x + 7} {SILL - 3.6} {x + 7} {SILL}Z" fill="#1E1E23"/>'
            f'<rect x="{x - 7}" y="398.4" width="14" height="3.8" rx="1.2" fill="#26262C"/>'
            f'<path d="M{x - 3.4} 403.5 Q{x - 5} 406 {x - 3.6} 409" stroke="#5A5A64" stroke-width=".8" fill="none" stroke-linecap="round"/>'
            # Santa: white beard body, pink face, red hat with a pompom
            f'<path d="M{x - 5} 398.6 Q{x - 5.4} 390 {x} 389.4 Q{x + 5.4} 390 {x + 5} 398.6Z" fill="#FBF7F0"/>'
            f'<ellipse cx="{x}" cy="391.6" rx="2.6" ry="1.9" fill="#F2C3A8"/>'
            f'<circle cx="{x - 1}" cy="391.4" r=".35" fill="#3A2A24"/><circle cx="{x + 1}" cy="391.4" r=".35" fill="#3A2A24"/>'
            f'<path d="M{x - 3.6} 390 Q{x} 384 {x + 1.4} 382.4 Q{x + 3.4} 385 {x + 3.6} 390Z" fill="{RED}"/>'
            f'<rect x="{x - 4}" y="389" width="8" height="1.8" rx=".9" fill="#FFFFFF"/>'
            f'<circle cx="{x + 1.8}" cy="382.4" r="1.3" fill="#FFFFFF"/>'
            f'<path d="M{x - 3} 396 Q{x} 397.6 {x + 3} 396" stroke="#E4DCCF" stroke-width=".6" fill="none"/>')


def _brush_tree(x):
    """a bottle-brush tree: a frosted green cone on a wooden spool"""
    rnd = random.Random(31)
    tip, base, half = 354, 413, 14
    left, right = [], []
    steps = 14
    for i in range(steps + 1):
        t = i / steps
        y = tip + (base - tip) * t
        jag = (2.2 if i % 2 else 0) * t + rnd.uniform(-.4, .4)
        left.append(f'{_f(x - half * t - jag)} {_f(y)}')
        right.append(f'{_f(x + half * t + jag)} {_f(y)}')
    cone = 'M' + ' L'.join(left) + f' Q{x} {base + 2.6} ' + ' L'.join(reversed(right)) + 'Z'
    tufts = []
    for _ in range(90):
        t = rnd.uniform(.08, 1)
        y = tip + (base - tip) * t
        dx = rnd.uniform(-1, 1) * half * t * .92
        col = rnd.choice(('#2E5B3E', '#3B6E4A', '#24492F', '#477E55'))
        tufts.append(f'<ellipse cx="{_f(x + dx)}" cy="{_f(y)}" rx="{_f(rnd.uniform(1.6, 3))}" ry=".8" '
                     f'transform="rotate({rnd.randint(-35, 35)} {_f(x + dx)} {_f(y)})" fill="{col}"/>')
    snow = ''.join(f'<circle cx="{_f(x + rnd.uniform(-1, 1) * half * t * .95)}" cy="{_f(tip + (base - tip) * t)}" r="{_f(rnd.uniform(.4, .9))}"/>'
                   for t in [rnd.uniform(.05, 1) for _ in range(48)])
    beads = ''.join(f'<circle cx="{_f(x + rnd.uniform(-1, 1) * half * t * .85)}" cy="{_f(tip + (base - tip) * t)}" r=".75"/>'
                    for t in [rnd.uniform(.15, .95) for _ in range(12)])
    return (f'{_shadow(x, 9)}'
            f'<rect x="{x - 4.5}" y="413" width="9" height="7" rx="1" fill="#C79F72"/>'
            f'<rect x="{x - 5.5}" y="412" width="11" height="2" rx=".8" fill="#B08658"/><rect x="{x - 5.5}" y="418.4" width="11" height="1.8" rx=".8" fill="#B08658"/>'
            f'<path d="{cone}" fill="#2B553A"/>{"".join(tufts)}'
            f'<g fill="#FFFFFF" opacity=".85">{snow}</g><g fill="#E9D9A6">{beads}</g>'
            f'<circle cx="{x}" cy="{tip - .6}" r="1.2" fill="#F2C46A"/>')


def _snowman(x):
    return (f'{_shadow(x, 5.5)}'
            f'<circle cx="{x}" cy="414.6" r="5.4" fill="#FBF8F2" stroke="#DCD3C6" stroke-width=".5"/>'
            f'<circle cx="{x}" cy="406.2" r="3.8" fill="#FBF8F2" stroke="#DCD3C6" stroke-width=".5"/>'
            f'<path d="M{x - 3.6} 409.4 Q{x} 411.2 {x + 3.6} 409.4 L{x + 3.4} 411 Q{x} 412.6 {x - 3.4} 411Z" fill="{RED}"/>'
            f'<path d="M{x + 2} 410.8 l1.2 3.6 l1.2 -.4 l-.8 -3.4Z" fill="#A92E26"/>'
            f'<circle cx="{x - 1.2}" cy="405.6" r=".4" fill="#2E2622"/><circle cx="{x + 1.2}" cy="405.6" r=".4" fill="#2E2622"/>'
            f'<path d="M{x} 406.8 l2.2 .5 l-2.2 .4Z" fill="#E58A3A"/>'
            f'<circle cx="{x}" cy="414" r=".5" fill="#2E2622"/><circle cx="{x}" cy="416.4" r=".5" fill="#2E2622"/>'
            f'<path d="M{x - 3.6} 403.6 Q{x - 1} 397 {x + 2.6} 397.4 Q{x + 3.2} 400.4 {x + 3.6} 403.6Z" fill="{RED}"/>'
            f'<rect x="{x - 4}" y="402.6" width="8" height="1.8" rx=".9" fill="#FFFFFF"/>'
            f'<circle cx="{x + 2.8}" cy="397.4" r="1.1" fill="#FFFFFF"/>')


def _santa_hat(x):
    """a red felt Santa-hat cone with 'Merry Christmas' across it"""
    return (f'{_shadow(x, 14)}'
            f'<path d="M{x - 12.5} 419 L{x - 1.6} 388.4 Q{x} 385.6 {x + 1.6} 388.4 L{x + 12.5} 419Z" fill="url(#gXmasFelt)"/>'
            f'<path d="M{x - 13.4} 416 Q{x} 418.8 {x + 13.4} 416 V420 Q{x} 422.8 {x - 13.4} 420Z" fill="#F6F0E4"/>'
            f'<circle cx="{x}" cy="386.6" r="3" fill="#FBF7F0"/>'
            f'<text x="{x - .4}" y="405.6" text-anchor="middle" font-family="\'Brush Script MT\', \'Snell Roundhand\', cursive" '
            f'font-style="italic" font-size="6.4" fill="#FFFFFF" stroke="#8E241D" stroke-width=".25" paint-order="stroke" '
            f'transform="rotate(-6 {x} 404)">Merry Christmas</text>')


def _roses(x):
    """dried red roses in a clear glass bottle"""
    heads = [(x - 4, 377), (x + 4.6, 371.6), (x + 1, 384.4)]
    stems = ''.join(f'<path d="M{_f(x + (hx - x) * .2)} 417 Q{_f(x + (hx - x) * .5)} 398 {_f(hx)} {_f(hy + 3)}" stroke="#4F6A3E" stroke-width=".9" fill="none"/>' for hx, hy in heads)
    leaves = (f'<path d="M{x - 2} 394 q-5 -3 -7 1 q4 1.6 7 -1Z M{x + 2.6} 389 q5 -3.4 7.4 .4 q-4 2 -7.4 -.4Z M{x} 399 q-4.6 -1 -5.4 2.8 q3.6 .2 5.4 -2.8Z" fill="#5E7A50"/>')
    roses = ''.join(f'<circle cx="{_f(hx)}" cy="{_f(hy)}" r="4.2" fill="#7E1A24"/>'
                    f'<path d="M{_f(hx - 2.4)} {_f(hy + .6)} Q{_f(hx - 1)} {_f(hy - 3)} {_f(hx + 2)} {_f(hy - 1)} Q{_f(hx + 1.4)} {_f(hy + 2)} {_f(hx - .6)} {_f(hy + .8)}" '
                    f'stroke="#55101A" stroke-width=".8" fill="none"/>'
                    f'<path d="M{_f(hx - 3)} {_f(hy - 1.6)} Q{_f(hx - 1.4)} {_f(hy - 3.8)} {_f(hx + .6)} {_f(hy - 3.8)}" stroke="#A23A42" stroke-width=".7" fill="none"/>'
                    for hx, hy in heads)
    return (f'{_shadow(x, 8)}{stems}{leaves}{roses}'
            f'<path d="M{x - 7} {SILL} Q{x - 8.4} 410 {x - 4} 404 V399 H{x + 4} V404 Q{x + 8.4} 410 {x + 7} {SILL}Z" '
            f'fill="#DDEBEE" opacity=".45" stroke="#B8CBCF" stroke-width=".6"/>'
            f'<path d="M{x - 6.6} 411 Q{x} 412.2 {x + 6.6} 411" stroke="#B8CBCF" stroke-width=".5" fill="none"/>'
            f'<path d="M{x - 4.6} 407 Q{x - 6} 412 {x - 5} 417" stroke="#FFFFFF" stroke-width="1" fill="none" opacity=".8" stroke-linecap="round"/>')


def _lantern(x, y0=SILL):
    """a little white lantern with a warm light inside (glow() lights it up after dark)"""
    return (f'{_shadow(x, 9)}'
            f'<rect x="{x - 8}" y="{y0 - 3.2}" width="16" height="3.2" rx="1" fill="#EFE8DA"/>'
            f'<rect x="{x - 6.4}" y="{y0 - 19}" width="12.8" height="16" fill="#FFE3A2"/>'
            f'<circle cx="{x}" cy="{y0 - 11}" r="4.2" fill="#FFF3CF"/>'
            f'<g fill="#FFFFFF"><circle cx="{x - 2}" cy="{y0 - 12}" r=".6"/><circle cx="{x + 1.6}" cy="{y0 - 9.4}" r=".6"/><circle cx="{x + .6}" cy="{y0 - 13.6}" r=".6"/></g>'
            f'<path d="M{x - 6.4} {y0 - 19} V{y0 - 3} M{x + 6.4} {y0 - 19} V{y0 - 3}" stroke="#F4EFE4" stroke-width="1.8"/>'
            f'<path d="M{x - 9} {y0 - 18.6} H{x + 9} L{x + 4} {y0 - 25} H{x - 4}Z" fill="#F4EFE4"/>'
            f'<path d="M{x - 9} {y0 - 18.6} H{x + 9} V{y0 - 17.4} H{x - 9}Z" fill="#DDD4C4"/>'
            f'<rect x="{x - 2.6}" y="{y0 - 27}" width="5.2" height="2.4" rx="1" fill="#E8E0D0"/>'
            f'<circle cx="{x}" cy="{y0 - 30.4}" r="2.8" fill="none" stroke="#E8E0D0" stroke-width="1.1"/>')


def _pine(spines, seed):
    """sprays of fresh pine (long soft needles) along a few curved stems"""
    rnd = random.Random(seed)
    greens = ['#2F6B3F', '#3C7F4A', '#4E9658', '#2A5E38', '#35704A']
    out = []
    for p0, p1, p2 in spines:
        out.append(f'<path d="M{_f(p0[0])} {_f(p0[1])} Q{_f(p1[0])} {_f(p1[1])} {_f(p2[0])} {_f(p2[1])}" stroke="#5B4A34" stroke-width=".9" fill="none"/>')
        n = int(math.dist(p0, p2) / 2.2)
        for i in range(n + 1):
            x, y = _q(p0, p1, p2, i / n)
            for side in (-1, 1):
                a = math.degrees(math.atan2(p2[1] - p0[1], p2[0] - p0[0])) + side * rnd.uniform(35, 70) + 12
                rx = rnd.uniform(3.4, 6.2)
                cx, cy = x + math.cos(math.radians(a)) * rx * .8, y + math.sin(math.radians(a)) * rx * .8
                out.append(f'<ellipse cx="{_f(cx)}" cy="{_f(cy)}" rx="{_f(rx)}" ry="1" transform="rotate({_f(a)} {_f(cx)} {_f(cy)})" fill="{rnd.choice(greens)}"/>')
    return ''.join(out)


def _bud(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="2.6" fill="#7A1A22"/>'
            f'<path d="M{x - 1.4} {y + .4} Q{x} {y - 2} {x + 1.6} {y}" stroke="#4E0E16" stroke-width=".7" fill="none"/>')


def sill():
    runner = 'M640 415.6 H922 V420 H640Z'
    front = 'M700 420 H922 V441.4 Q884 443 846 441.2 Q790 439.6 738 441.6 Q718 442.4 706 442Z'
    drape = 'M640 420 H712 L708 442 C703 452 696 466 690 483 C683 475 668 463 652 453 C646 448 640 444 640 438Z'
    back_pine = _pine([((636, 415), (700, 407), (770, 417)), ((650, 414), (690, 404), (736, 409))], 7)
    front_pine = _pine([((640, 417), (668, 426), (697, 455)), ((644, 418), (682, 420), (712, 432)), ((652, 416), (676, 438), (676, 466))], 9)
    return f'''
        <!-- Christmas: a plaid runner on the windowsill with pine, candles, a little tree and trinkets -->
        <g class="xmas" pointer-events="none" aria-hidden="true">
          <path d="{drape}" fill="#000" opacity=".14" transform="translate(2.4 2)"/>
          <path d="{front}" fill="#000" opacity=".12" transform="translate(0 2)"/>
          <path d="{runner}" fill="url(#pXmasPlaid)"/>
          <path d="{runner}" fill="#FFFFFF" opacity=".16"/>
          <path d="{front}" fill="url(#pXmasPlaid)"/>
          <path d="{drape}" fill="url(#pXmasPlaidB)"/>
          <path d="M640 420 H922" stroke="#5E1015" stroke-width=".8" opacity=".5"/>
          <path d="M704 424 C700 446 694 464 690 481 M682 432 C680 448 676 462 672 470" stroke="#3E0A0E" stroke-width="2.4" opacity=".18" fill="none" stroke-linecap="round"/>
          <path d="M690 430 C688 446 684 458 681 466" stroke="#FFFFFF" stroke-width="1.6" opacity=".12" fill="none" stroke-linecap="round"/>
          {back_pine}
          {_santa_stick(688)}
          {_taper(*FLAMES[0])}
          {_brush_tree(752)}
          {_snowman(734)}
          {_taper(*FLAMES[1])}
          {_santa_hat(824)}
          {_roses(853)}
          {_lantern(LANTERN[0])}
          {front_pine}
          {_bud(674, 421)}{_bud(696, 427)}{_bud(666, 440)}
        </g>'''


# ------------------------------------------------------------------ knitted stockings on a peg rail (right wall)
def _stocking(x, y, body, cuff, pattern, s=1.0):
    """a knitted stocking hanging from a loop at (x, y), toe to the left"""
    shape = 'M-9 6 H9 V38 Q9 46 2 50 L-10 56 Q-19 60 -21 52 Q-22 46 -15 43 L-9 39Z'
    knit = ''.join(f'<path d="M-8 {yy} l1.8 1.6 l1.8 -1.6 l1.8 1.6 l1.8 -1.6 l1.8 1.6 l1.8 -1.6 l1.8 1.6 l1.8 -1.6" '
                   f'stroke="#000" stroke-opacity=".1" stroke-width=".6" fill="none"/>' for yy in range(16, 40, 4))
    deco = {
        'band': f'<path d="M-9 22 H9 V28 H-9Z" fill="{cuff}"/><path d="M-9 25 l2.2 -2 l2.2 2 l2.2 -2 l2.2 2 l2.2 -2 l2.2 2 l2.2 -2 l2.2 2" stroke="{body}" stroke-width="1" fill="none"/>'
                f'<path d="M-15 43 Q-22 46 -21 52 Q-19 60 -10 56 L-8 55 Q-13 50 -15 43Z" fill="{cuff}"/>',
        'flake': f'<path d="M0 22 v14 M-6 25.5 l12 7 M-6 32.5 l12 -7" stroke="{cuff}" stroke-width="1.3" stroke-linecap="round"/>'
                 f'<path d="M2 50 Q9 46 9 38 V44 Q8 50 2 52Z" fill="{cuff}" opacity=".9"/>',
        'dots': ''.join(f'<circle cx="{dx}" cy="{dy}" r="1.2" fill="{cuff}"/>' for dx, dy in ((-5, 18), (3, 20), (-2, 26), (5, 29), (-5, 33), (2, 36), (-7, 44), (-14, 50), (0, 43)))
                + f'<path d="M-15 43 Q-22 46 -21 52 Q-19 60 -10 56 L-8 55 Q-13 50 -15 43Z" fill="{cuff}"/>',
    }[pattern]
    return (f'<g transform="translate({_f(x)} {_f(y)}) scale({s})">'
            f'<path d="{shape}" fill="#000" opacity=".14" transform="translate(1.6 1.8)"/>'
            f'<path d="{shape}" fill="{body}"/>{deco}{knit}'
            f'<path d="M-6 10 V38" stroke="#FFFFFF" stroke-width="1.4" opacity=".14" stroke-linecap="round"/>'
            f'<rect x="-10.5" y="1" width="21" height="11" rx="2.6" fill="#F6F0E4"/>'
            f'<path d="M-9 4 H9 M-9 7 H9 M-9 10 H9" stroke="#E2D8C6" stroke-width=".7"/>'
            f'<path d="M-2.4 1.6 Q0 -6 2.4 1.6" stroke="#E2D8C6" stroke-width="1.2" fill="none"/></g>')


def stockings():
    x0, x1, y = 1148, 1252, 262
    pegs = [1166, 1200, 1234]
    return f'''
        <!-- Christmas: three knitted stockings on a little peg rail -->
        <g class="xmas" pointer-events="none" aria-hidden="true">
          <rect x="{x0}" y="{y + 2}" width="{x1 - x0}" height="10" rx="2" fill="#000" opacity=".1" transform="translate(1.6 2)"/>
          <rect x="{x0}" y="{y}" width="{x1 - x0}" height="10" rx="2" fill="#C9A37A"/>
          <rect x="{x0}" y="{y}" width="{x1 - x0}" height="2.4" rx="1.2" fill="#DDBD95"/>
          <rect x="{x0}" y="{y + 8}" width="{x1 - x0}" height="2" rx="1" fill="#A8845E"/>
          {''.join(f'<rect x="{p - 2.2}" y="{y + 4}" width="4.4" height="6" rx="1.2" fill="#9E7A55"/><circle cx="{p}" cy="{y + 11}" r="2.6" fill="#B38D64"/>' for p in pegs)}
          {_stocking(pegs[0], y + 10, RED, '#F6F0E4', 'band')}
          {_stocking(pegs[1], y + 12, '#F3E9D6', RED, 'flake')}
          {_stocking(pegs[2], y + 10, '#3E6E4A', '#F6F0E4', 'dots')}
          {_bow(pegs[1], y + 2, .7)}
        </g>'''


# ------------------------------------------------------------------ the glow, over the night tint
def glow():
    tw = ['t1', 't2', 't3']
    halos = ''.join(f'<circle class="{tw[i % 3]}" cx="{_f(x)}" cy="{_f(y)}" r="6.5" fill="#FFD27A" filter="url(#xmasBlur)"/>' for i, (x, y) in enumerate(BULBS))
    cores = ''.join(f'<circle class="{tw[i % 3]}" cx="{_f(x)}" cy="{_f(y)}" r="1.8" fill="#FFF4D2"/>' for i, (x, y) in enumerate(BULBS))
    flames = ''.join(f'<circle cx="{x}" cy="{y - 7}" r="9" fill="#FFC86A" filter="url(#xmasBlur)"/><circle cx="{x}" cy="{y - 6}" r="1.6" fill="#FFF4D2"/>' for x, y in FLAMES)
    flames += f'<circle cx="{LANTERN[0]}" cy="{LANTERN[1]}" r="13" fill="#FFD27A" filter="url(#xmasBlur)" class="t3"/>'
    return f'''
        <!-- Christmas: the fairy lights glow after dark -->
        <g class="xmas xmas-glow" pointer-events="none">
          <filter id="xmasBlur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="2.6"/></filter>
          <circle cx="{_f(_place(52, 458)[0])}" cy="{_f(_place(52, 458)[1])}" r="20" fill="#FFE29A" filter="url(#xmasBlur)" class="t2"/>
          {halos}
          {cores}
          {flames}
        </g>'''


# ------------------------------------------------------------------ the Christmas mug
def mug():
    """the desk mug's Christmas look: red glaze with a white knit band and a snowflake, hot cocoa
    under whipped cream and sprinkles, and a candy cane hooked over the rim. It sits inside
    the mug object in gen_room.py, which hides the everyday pink mug while it's up."""
    body = 'M910 552 V583 Q910 587.5 914.5 587.5 H939.5 Q944 587.5 944 583 V552Z'
    knit = ' '.join(f'M{_f(x)} 560.6 l1.7 1.8 l1.7 -1.8' for x in [911.4 + i * 3.4 for i in range(9)])
    dots = ''.join(f'<circle cx="{_f(912.6 + i * 3.4)}" cy="557.6" r=".55"/>' for i in range(10))
    flake = ' '.join(f'M927 573 l{_f(math.cos(math.radians(a)) * 5.6)} {_f(math.sin(math.radians(a)) * 5.6)}' for a in range(-90, 270, 60))
    tips = ' '.join(f'M{_f(927 + math.cos(math.radians(a)) * 3.4 + math.cos(math.radians(a + 50)) * 1.6)} {_f(573 + math.sin(math.radians(a)) * 3.4 + math.sin(math.radians(a + 50)) * 1.6)} '
                    f'L{_f(927 + math.cos(math.radians(a)) * 3.4)} {_f(573 + math.sin(math.radians(a)) * 3.4)} '
                    f'L{_f(927 + math.cos(math.radians(a)) * 3.4 + math.cos(math.radians(a - 50)) * 1.6)} {_f(573 + math.sin(math.radians(a)) * 3.4 + math.sin(math.radians(a - 50)) * 1.6)}'
                    for a in range(-90, 270, 60))
    rnd = random.Random(4)
    sprinkles = ''.join(f'<rect x="{_f(rnd.uniform(919, 934))}" y="{_f(rnd.uniform(546.5, 551))}" width="2" height=".7" rx=".35" '
                        f'transform="rotate({rnd.randint(-60, 60)} 927 549)" fill="{rnd.choice((RED, "#4E8A55", "#F2C46A"))}"/>' for _ in range(9))
    cane = ('M935.4 566 V551.4 Q935.4 545.4 940.6 545.4 Q945.8 545.4 945.8 550.6')
    return f'''
          <g class="xmas">
          <path fill-rule="evenodd" d="M943 556.4 C962.4 556.4 962.4 581.6 943 581.6Z M943 562 C954.8 562 954.8 576 943 576Z" fill="#A92E26"/>
          <path d="M945 557.8 C957.6 558.6 959.6 570 956 576" stroke="#E2665A" stroke-width="1.1" fill="none" stroke-linecap="round" opacity=".7"/>
          <path d="{body}" fill="url(#gXmasMug)"/>
          <rect x="910" y="555.4" width="34" height="8.4" fill="#F6EEDF"/>
          <path d="{knit}" stroke="{RED}" stroke-width="1" fill="none" stroke-linejoin="round"/>
          <g fill="#4E8A55">{dots}</g>
          <path d="M910.3 584.3 H943.7 Q943.4 587.5 939.5 587.5 H914.5 Q910.6 587.5 910.3 584.3Z" fill="#EBDCCB"/>
          <rect x="913.4" y="565" width="1.7" height="16" rx=".85" fill="#FFFFFF" opacity=".35"/>
          <path d="{flake} {tips}" stroke="#F6EEDF" stroke-width="1.1" stroke-linecap="round" fill="none"/>
          <ellipse cx="927" cy="552" rx="17" ry="3.7" fill="#F6EEDF"/>
          <ellipse cx="927" cy="552.3" rx="15.4" ry="2.9" fill="#C8463A"/>
          <ellipse cx="927" cy="553" rx="14.2" ry="2.3" fill="#5A3322"/>
          <path d="M915.6 552.6 Q915 547.4 920 546.8 Q921.4 542.6 926.4 543.2 Q931 542 933 546 Q938.6 546.4 938.2 552.4 Q927 555.4 915.6 552.6Z" fill="#FFFBF3"/>
          <path d="M919 549.6 Q923 547.6 926.6 549.2 M927.6 546.4 Q931 545 933.4 547.4" stroke="#E6DACB" stroke-width=".8" fill="none" stroke-linecap="round"/>
          {sprinkles}
          <path d="{cane}" stroke="#FBF6EC" stroke-width="2.6" fill="none" stroke-linecap="round"/>
          <path d="{cane}" stroke="{RED}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-dasharray="1.6 1.8"/>
          </g>'''


_PLAID = ('<rect width="11" height="11" fill="#B5262C"/><rect y="3" width="11" height="4" fill="#5A0E14" opacity=".5"/>'
          '<rect x="3" width="4" height="11" fill="#5A0E14" opacity=".5"/><rect y="4.6" width="11" height=".8" fill="#24382A" opacity=".7"/>'
          '<rect x="4.6" width=".8" height="11" fill="#24382A" opacity=".7"/><rect y="9.2" width="11" height=".5" fill="#F3E7CF" opacity=".85"/>'
          '<rect x="9.2" width=".5" height="11" fill="#F3E7CF" opacity=".85"/>')

DEFS = [
    f'<pattern id="pXmasPlaid" width="11" height="11" patternUnits="userSpaceOnUse">{_PLAID}</pattern>',
    f'<pattern id="pXmasPlaidB" width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(32)">{_PLAID}</pattern>',
    '<linearGradient id="gXmasFelt" x1="0" y1="0" x2="1" y2="0"><stop offset=".5" stop-color="#C8463A"/><stop offset=".5" stop-color="#A92E26"/></linearGradient>',
    '<linearGradient id="gXmasMug" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C33A30"/><stop offset=".3" stop-color="#DA5547"/>'
    '<stop offset=".6" stop-color="#BE342B"/><stop offset="1" stop-color="#982720"/></linearGradient>',
]
