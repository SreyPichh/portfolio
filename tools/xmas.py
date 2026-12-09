"""Christmas decorations for the home office (used by gen_room.py).

Everything here is drawn inside groups with class "xmas". They stay hidden until
script.js sets data-season="christmas" on <html> (1 December to 6 January, or with
?season=christmas in the address), so the room goes back to normal on its own.

    garland()     pine swags with warm fairy lights along the curtain rod, red bows at the rings
    snowflakes()  paper snowflakes stuck on the window glass
    tree()        a fir in a vintage painted style, with presents, in front of the floor lamp (clickable),
                  plus a sprig of holly on the wall clock
    glow()        the lights' glow, drawn over the night tint so they shine after dark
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


# ------------------------------------------------------------------ the glow, over the night tint
def glow():
    tw = ['t1', 't2', 't3']
    halos = ''.join(f'<circle class="{tw[i % 3]}" cx="{_f(x)}" cy="{_f(y)}" r="6.5" fill="#FFD27A" filter="url(#xmasBlur)"/>' for i, (x, y) in enumerate(BULBS))
    cores = ''.join(f'<circle class="{tw[i % 3]}" cx="{_f(x)}" cy="{_f(y)}" r="1.8" fill="#FFF4D2"/>' for i, (x, y) in enumerate(BULBS))
    return f'''
        <!-- Christmas: the fairy lights glow after dark -->
        <g class="xmas xmas-glow" pointer-events="none">
          <filter id="xmasBlur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="2.6"/></filter>
          <circle cx="{_f(_place(52, 458)[0])}" cy="{_f(_place(52, 458)[1])}" r="20" fill="#FFE29A" filter="url(#xmasBlur)" class="t2"/>
          {halos}
          {cores}
        </g>'''


DEFS = [
    '<linearGradient id="gXmasFelt" x1="0" y1="0" x2="1" y2="0"><stop offset=".5" stop-color="#C8463A"/><stop offset=".5" stop-color="#A92E26"/></linearGradient>',
]
