"""Reusable pieces for the site's project pictures (360 x 200 scenes). Colours, people, objects, motion.
A piece returns an SVG string. Lengths that stand for a number are always passed in as n * unit, never typed by eye."""
INK, INK2, NAVY, WHITE = '#0f1d2e', '#33475c', '#1f3a5f', '#ffffff'
COIN, COIN_EDGE, WATER, HEDGE, RED, SUN = '#ffc93c', '#b67a00', '#2f9be0', '#2f8f4e', '#e2483d', '#ffd24a'
SKIN = '#e0a878'   # one tone for everyone in a picture: a job or a pay level is never told by skin
FONT = "font-family='Inter,Segoe UI,Roboto,Arial,sans-serif'"
# --loop is 'infinite' only on a demo page. On the site each entrance plays once and the final frame stays.
CSS = """
.up{animation:up var(--t,7s) cubic-bezier(.2,.9,.3,1) var(--loop,1) both;transform-box:fill-box;transform-origin:50% 100%}
@keyframes up{0%{transform:scaleY(0)}14%,100%{transform:none}}
.drop{animation:drop var(--t,7s) cubic-bezier(.3,1.3,.5,1) var(--loop,1) both}
@keyframes drop{0%{transform:translateY(-46px);opacity:0}8%{opacity:1}12%,100%{transform:none;opacity:1}}
.move{animation:move var(--t,7s) cubic-bezier(.2,.9,.3,1) var(--loop,1) both}
@keyframes move{0%{transform:translate(var(--x,0),var(--y,0))}20%,100%{transform:none}}
.wipe{animation:wipe var(--t,7s) linear var(--loop,1) both}
@keyframes wipe{0%{clip-path:inset(0 100% 0 0)}35%,100%{clip-path:inset(0 0 0 0)}}
.drive{animation:drive 3s linear var(--bg,3) both}
@keyframes drive{from{transform:translateX(var(--x))}to{transform:none}}
.bob{animation:bob 1.6s ease-in-out var(--bg,4) alternate}
@keyframes bob{to{transform:translateY(-3px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""

def text(x, y, s, size=13, fill=INK, weight=600, anchor='middle'):
    assert size >= 11.5, 'label too small for a phone'
    return f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' font-weight='{weight}' fill='{fill}' text-anchor='{anchor}' {FONT}>{s}</text>"

def sky(top, bottom, key):
    return (f"<defs><linearGradient id='sky-{key}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bottom}'/></linearGradient></defs><rect width='360' height='200' fill='url(#sky-{key})'/>")

def ground(y, fill): return f"<rect y='{y}' width='360' height='{200-y}' fill='{fill}'/>"
def dashed(x1, x2, y, c=WHITE): return f"<path d='M{x1} {y:.1f} H{x2}' stroke='{c}' stroke-width='1.8' stroke-dasharray='4 4'/>"
def moving(s, x=0, y=0, delay=0): return f"<g class='move' style='--x:{x:.1f}px;--y:{y:.1f}px;animation-delay:{delay}s'>{s}</g>"
def bobbing(s): return f"<g class='bob'>{s}</g>"

def hdb(x, y, w, h, wall='#cfe3f2', win='#a9c9e0'):
    o = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{wall}'/>"
    for r in range(int((h-22)//13)):
        for k in range(int((w-6)//11)):
            o += f"<rect x='{x+5+k*11}' y='{y+7+r*13}' width='6.5' height='6.5' fill='{win}'/>"
    return o

def car(x, y, c=RED, s=1, win='#e4f5ff'):
    return (f"<g transform='translate({x:.1f} {y:.1f}) scale({s})'><path d='M-24 -6 q0 -7 7 -8 l5 -8 q2 -4 7 -4 h10 q5 0 8 4 l5 8 q7 1 7 8 v4 h-49z' fill='{c}'/>"
            f"<path d='M-10 -14 l4 -6 q1 -2 3 -2 h3 v8z M3 -14 v-8 h3 q3 0 4 2 l4 6z' fill='{win}'/>"
            + ''.join(f"<circle cx='{k}' cy='-2' r='5.5' fill='{INK}'/><circle cx='{k}' cy='-2' r='2' fill='#fff'/>" for k in (-13, 13)) + "</g>")

def motorbike(x, y, c='#0b6e99', s=1):
    return (f"<g transform='translate({x:.1f} {y:.1f}) scale({s})'><circle cx='-14' cy='-7' r='7' fill='none' stroke='{INK}' stroke-width='3.4'/><circle cx='15' cy='-7' r='7' fill='none' stroke='{INK}' stroke-width='3.4'/>"
            f"<path d='M-14 -7 L-6 -17 H6 L15 -7 M6 -17 L10 -26 H4' fill='none' stroke='{INK}' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/><path d='M-17 -19 h12 l3 3 h9 l-3 9 h-11 q-4 -6 -10 -8z' fill='{c}'/></g>")

def person(x, y, shirt='#0048b1', hat=None, apron=None, s=.95, arm=False, mood=1):
    o = f"<g transform='translate({x:.1f} {y:.1f}) scale({s})'><path d='M-6 0 v-13 h12 v13 h-4.6 v-9 h-2.8 v9z' fill='{INK}'/>"
    if arm: o += f"<path d='M7 -26 L15 -42' stroke='{SKIN}' stroke-width='4.4' stroke-linecap='round'/>"
    o += f"<path d='M-9 -13 v-11 q0 -7 7 -7 h4 q7 0 7 7 v11z' fill='{shirt}'/>"
    if apron: o += f"<path d='M-5 -13 v-12 h10 v12z' fill='{apron}'/>"
    o += f"<circle cy='-38' r='7.6' fill='{SKIN}'/><circle cx='-2.6' cy='-38' r='1' fill='{INK}'/><circle cx='2.6' cy='-38' r='1' fill='{INK}'/>"
    o += f"<path d='M-2.6 {-35 if mood>0 else -33.6} q2.6 {2.4*mood} 5.2 0' stroke='{INK}' fill='none' stroke-linecap='round'/>"
    if hat: o += f"<path d='M-13 -41 q13 -5 26 0 l-1 2 q-12 -4 -24 0z M-6.5 -42 q0 -8 6.5 -8 t6.5 8z' fill='{hat}'/>"
    else: o += f"<path d='M-7.8 -38.5 q-.5 -8.500 7.8 -8.500 t7.8 8.5 q-3 -4.6 -7.8 -4.6 t-7.8 4.6z' fill='{INK}'/>"
    return o + "</g>"

def stack(cx, base, n, unit, w=38, fill=COIN, edge=COIN_EDGE, delay=0, paper=False, still=False):
    """n flat pieces, each `unit` tall. A fraction of a piece is drawn as a thinner one, so the height is n * unit."""
    o, k = '', int(n + 1e-9)
    for i in range(k + (n - k > .02)):
        h = unit if i < k else (n - k) * unit
        top = base - i*unit - h
        cls = '' if still else f"class='drop' style='animation-delay:{delay+i*.035:.2f}s'"
        o += f"<rect {cls} x='{cx-w/2+((i*7)%3-1)*.8:.1f}' y='{top+.3:.1f}' width='{w}' height='{max(h-.5,.5):.1f}' rx='{.4 if paper else min(1.7,h/2):.1f}' fill='{fill}' stroke='{edge}' stroke-width='.6'/>"
    return o

def tap(x, y, c='#6a3c75'):
    return (f"<path d='M{x-26} {y-15} h18 q10 0 10 10 v5 h-7 v-4 q0 -3 -3 -3 h-18z' fill='{c}'/>"
            f"<path d='M{x-18} {y-15} v-6 M{x-24} {y-22} h12' stroke='{c}' stroke-width='3.4' stroke-linecap='round'/>")

def glass(x, base, w, h, c): return f"<path d='M{x} {base-h} l2 {h} h{w-4} l2 -{h}' fill='none' stroke='{c}' stroke-width='1.6' stroke-linejoin='round'/>"

def ladder(x, top, bottom, w=18, c='#7a4a12'):
    o = f"<path d='M{x} {top:.1f} V{bottom} M{x+w} {top:.1f} V{bottom}' stroke='{c}' stroke-width='3' stroke-linecap='round'/>"
    return o + ''.join(f"<path d='M{x} {bottom-9-i*13} h{w}' stroke='{c}' stroke-width='2.4'/>" for i in range(int((bottom-top)//13)))

def hedge(x, base, w, h, c, dot, cls=''):
    o = f"<g {cls}><rect x='{x}' y='{base-h:.1f}' width='{w}' height='{h:.1f}' rx='7' fill='{c}'/>"
    return o + ''.join(f"<circle cx='{x+10+(i*0.618034%1)*(w-20):.1f}' cy='{base-10-(i+.5)/16*(h-20):.1f}' r='4' fill='{dot}'/>" for i in range(16)) + "</g>"

def balloon(x, y, c, label, s=1, ink=WHITE):
    return (f"<g transform='translate({x} {y:.1f}) scale({s})'><path d='M-8 24 L-5 34 M8 24 L5 34' stroke='{INK2}' stroke-width='1.4'/><rect x='-6' y='34' width='12' height='9' rx='2' fill='#7a4a12'/>"
            f"<path d='M0 -24 a24 24 0 0 1 24 24 q0 12 -15 25 h-18 q-15 -13 -15 -25 a24 24 0 0 1 24 -24z' fill='{c}'/>" + text(0, 6, label, 17, ink, 800) + "</g>")

def wrap(inner, alt, demo=False):
    """One finished picture. demo=True repeats the motion, for a page that compares styles."""
    loop = 'svg{--loop:infinite;--bg:infinite}' if demo else ''
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 360 200' role='img' aria-label=\"{alt}\"><style>{CSS}{loop}</style>{inner}</svg>"
