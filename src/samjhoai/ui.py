# ruff: noqa: E501  (markup and styles read better unwrapped)
"""Shared page frame: logo, animated 3D header and styles. Pure CSS and SVG: no scripts, no external assets."""

import time

LOGO = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64' width='64' height='64'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#ff8a65'/><stop offset='1' stop-color='#e85d3f'/></linearGradient></defs><path d='M32 0C50 0 64 13 64 31S50 62 32 62c-5 0-10-1-14-3L3 64l5-15C3 44 0 38 0 31 0 13 14 0 32 0z' fill='url(#g)'/><path fill='none' stroke='#fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M13 17h38v24H30l-11 9v-9h-6z'/><path fill='none' stroke='#fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M23 29h.1M32 29h.1M41 29h.1'/></svg>"""
SMALL = LOGO.replace("width='64' height='64'", "width='40' height='40'", 1)
FAVICON = "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64' width='64' height='64'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='%23ff8a65'/><stop offset='1' stop-color='%23e85d3f'/></linearGradient></defs><path d='M32 0C50 0 64 13 64 31S50 62 32 62c-5 0-10-1-14-3L3 64l5-15C3 44 0 38 0 31 0 13 14 0 32 0z' fill='url(%23g)'/><path fill='none' stroke='%23fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M13 17h38v24H30l-11 9v-9h-6z'/><path fill='none' stroke='%23fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M23 29h.1M32 29h.1M41 29h.1'/></svg>"
HERO = """<section class=hero><figure class=pal><span>Ji, batayein!</span><svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 160 180' width='160' height='180' role='img' aria-label='Samjhu the parrot'><ellipse cx='80' cy='171' rx='44' ry='6' fill='#000' opacity='.2'/><g><animateTransform attributeName='transform' type='translate' values='0 0;0 -5;0 0' dur='3.4s' repeatCount='indefinite'/><path d='M58 140l-22 38 24-10 6 12 10-36z' fill='#1b8f5a'/><ellipse cx='82' cy='112' rx='40' ry='52' fill='#2fbf71'/><ellipse cx='92' cy='124' rx='23' ry='34' fill='#b8f2c9'/><circle cx='82' cy='58' r='40' fill='#34d17c'/><path d='M62 24q6-20 24-18-10 6-8 18z' fill='#2fbf71'/><path d='M50 82q32 20 66 0' fill='none' stroke='#e8445a' stroke-width='7' stroke-linecap='round'/><circle cx='68' cy='52' r='12' fill='#fff'/><circle cx='102' cy='52' r='10' fill='#fff'/><g><circle cx='70' cy='53' r='6' fill='#111827'/><circle cx='72' cy='51' r='2.0' fill='#fff'/><circle cx='101' cy='53' r='6' fill='#111827'/><circle cx='103' cy='51' r='2.0' fill='#fff'/><animate attributeName='opacity' values='1;1;0;1' keyTimes='0;0.94;0.97;1' dur='4.2s' repeatCount='indefinite'/></g><path d='M84 58c22-6 36 6 28 24-4 8-10 6-12-2-6 2-14-4-16-22z' fill='#f0533b'/><path d='M88 74q8 10 14 6' fill='none' stroke='#b8321f' stroke-width='3'/><path d='M48 94c-20 16-20 46 2 60 20-10 24-38 14-58z' fill='#1ea866'/><path d='M46 122q10 4 20 0M48 136q9 4 17 0' fill='none' stroke='#157a49' stroke-width='3'/><path d='M42 56C40 24 60 14 82 14s42 12 42 42' fill='none' stroke='#2d2a32' stroke-width='7'/><rect x='32' y='46' width='17' height='28' rx='8' fill='#ff7a59'/><path d='M42 72q4 24 34 20' fill='none' stroke='#2d2a32' stroke-width='4'/><circle cx='78' cy='92' r='5' fill='#2d2a32'/><path d='M70 162v9M94 162v9' stroke='#6b4b3e' stroke-width='6' stroke-linecap='round'/></g></svg><figcaption>Samjhu</figcaption></figure><div class=words><h3>Samajh aaye to jawab, warna staff</h3><span class=badge>Roman Urdu + English</span><span class=badge>Refunds need a person</span><span class=badge>Hands over when unsure</span></div><div class=scene aria-hidden=true><div class=world><span class='ring r1'></span><span class='ring r2'></span><b class=say style='transform:translate3d(92px,-44px,0px)'><u>Salam!</u></b><b class=say style='transform:translate3d(46px,6px,80px)'><u>Order 1001?</u></b><b class=say style='transform:translate3d(-46px,44px,80px)'><u>Refund</u></b><b class=say style='transform:translate3d(-92px,-44px,0px)'><u>Hello</u></b><b class=say style='transform:translate3d(-46px,6px,-80px)'><u>Shukriya</u></b><b class=say style='transform:translate3d(46px,44px,-80px)'><u>Kahan hai?</u></b></div></div></section>"""
CSS = """
:root{--bg:#f6f7f9;--card:#fff;--ink:#111827;--muted:#6b7280;--line:#e5e7eb;--accent:#ff8a65;--ok:#047857;--ok-bg:#ecfdf5;--warn:#b45309;--warn-bg:#fffbeb;--bad:#b91c1c;--bad-bg:#fef2f2}
@media (prefers-color-scheme:dark){:root{--bg:#0f1115;--card:#171a21;--ink:#e5e7eb;--muted:#9ca3af;--line:#2a2f3a;--accent:#ff8a65;--ok:#34d399;--ok-bg:#0c2a21;--warn:#fbbf24;--warn-bg:#2b210a;--bad:#f87171;--bad-bg:#2d1315}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,"Segoe UI",sans-serif}
header{background:var(--card);border-bottom:1px solid var(--line)}
header div{max-width:68rem;margin:0 auto;padding:.9rem 1.25rem;display:flex;align-items:center;gap:.75rem;flex-wrap:wrap}
.logo{width:2rem;height:2rem;border-radius:.5rem;background:var(--accent);color:#fff;display:grid;place-items:center;font-weight:700}
header h1{font-size:1.1rem;margin:0}header p{margin:0;color:var(--muted);font-size:.85rem}
nav{margin-left:auto;display:flex;gap:1rem}a{color:var(--accent);text-decoration:none}
main{max-width:68rem;margin:0 auto;padding:1.25rem}
h2{font-size:.8rem;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin:1.5rem 0 .6rem}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(10rem,1fr));gap:.75rem}
.stat,.card{background:var(--card);border:1px solid var(--line);border-radius:.75rem;padding:1rem}
.stat b{display:block;font-size:1.7rem;line-height:1.2}.stat span{color:var(--muted);font-size:.85rem}
.card{margin-bottom:.75rem}.row{display:flex;gap:.75rem;align-items:center;flex-wrap:wrap}
.badge{font-size:.75rem;font-weight:600;border-radius:99px;padding:.15rem .6rem;background:var(--line)}
.ok{color:var(--ok);background:var(--ok-bg)}.warn{color:var(--warn);background:var(--warn-bg)}.bad{color:var(--bad);background:var(--bad-bg)}
.note{border-radius:.5rem;padding:.45rem .75rem;margin:.5rem 0;font-size:.9rem}
.muted{color:var(--muted)}.right{margin-left:auto}
input,select,button{font:inherit;color:inherit}
input,select{background:var(--card);border:1px solid var(--line);border-radius:.5rem;padding:.45rem .65rem}
button{background:var(--accent);color:#fff;border:0;border-radius:.5rem;padding:.5rem 1rem;font-weight:600;cursor:pointer}
button.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}
table{width:100%;border-collapse:collapse;font-size:.9rem}th,td{text-align:left;padding:.45rem .5rem;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--muted);font-weight:600}code,pre{font:.85rem/1.5 Consolas,monospace}pre{background:var(--bg);border-radius:.5rem;padding:.75rem;overflow:auto;margin:.5rem 0}
.empty{text-align:center;color:var(--muted);padding:2rem}

.hero{background:radial-gradient(120% 140% at 85% 20%,color-mix(in srgb,var(--accent) 45%,#0b1020),#0b1020 70%);
color:#fff;border-radius:1rem;padding:1.5rem 2rem;display:flex;gap:1.5rem;align-items:center;justify-content:space-between;
margin-bottom:1.25rem;overflow:hidden;flex-wrap:wrap}
.hero h3{font-size:1.7rem;line-height:1.25;margin:0 0 .8rem;max-width:24rem}
.hero .badge{background:rgba(255,255,255,.14);color:#fff;margin-right:.35rem;display:inline-block;margin-bottom:.35rem}
.pal{margin:0;text-align:center;font:600 12px system-ui;position:relative}
.pal span{display:inline-block;background:#fff;color:#111827;border-radius:12px 12px 12px 2px;padding:5px 11px;margin-bottom:2px}
.pal svg{display:block;width:9.5rem;height:auto;margin:0 auto}.words{flex:1;min-width:14rem}
.scene{width:17rem;height:12.5rem;perspective:700px;position:relative;margin:0 auto}
.world{position:absolute;left:50%;top:50%;width:0;height:0;transform-style:preserve-3d;
animation:spin 16s linear infinite;animation-delay:var(--t,0s)}
.world>*{position:absolute;left:0;top:0;transform-style:preserve-3d}
@keyframes spin{from{transform:rotateX(-14deg) rotateY(0)}to{transform:rotateX(-14deg) rotateY(360deg)}}
@keyframes sway{0%,100%{transform:rotateX(8deg) rotateY(-34deg)}50%{transform:rotateX(-6deg) rotateY(34deg)}}
@keyframes sweep{0%,100%{translate:0 -62px}50%{translate:0 62px}}
@keyframes pulse{50%{box-shadow:0 0 22px 8px rgba(248,113,113,.75)}}
@keyframes counter{from{transform:rotateY(0)}to{transform:rotateY(-360deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
@media (max-width:40rem){.hero{padding:1.25rem}.hero h3{font-size:1.3rem}}
.card{box-shadow:0 1px 2px rgba(0,0,0,.05),0 8px 24px -18px rgba(0,0,0,.35)}
.stat{transition:transform .2s}.stat:hover{transform:translateY(-3px)}
header img{width:2.4rem;height:2.4rem}

.ring{width:184px;height:184px;margin:-92px;border-radius:50%;border:1.5px dashed rgba(167,243,208,.55)}
.r1{transform:rotateX(90deg)}.r2{transform:rotateY(60deg)}
.say u{display:block;translate:-50% -50%;animation:counter 16s linear infinite;animation-delay:var(--t,0s);white-space:nowrap;text-decoration:none;background:#fff;color:#065f46;
font:600 13px system-ui;padding:5px 11px;border-radius:14px 14px 14px 3px;box-shadow:0 6px 16px rgba(0,0,0,.3)}

:root{--bg:#fff4ec;--card:#fff;--ink:#33272a;--muted:#8a7276;--line:#f5ddd0;--accent:#e85d3f;--ok:#14804a;--ok-bg:#e2f7ea;--warn:#b45309;--warn-bg:#fff1d6;--bad:#c0262d;--bad-bg:#fde6e6}
body{font-family:'Trebuchet MS','Segoe UI',sans-serif;background-image:radial-gradient(#ffd9c7 1.5px,transparent 1.6px);background-size:22px 22px}
header{background:transparent;border:0}header div{flex-direction:column;text-align:center;gap:.3rem}nav{margin:0}header h1{font-size:1.7rem;color:var(--accent)}
.hero{background:linear-gradient(120deg,#ff8a65,#ffb26b);border-radius:2.5rem 2.5rem 2.5rem .5rem;color:#3a1d14}
.hero .badge{background:#fff;color:#b23b20}.scene .ring{border-color:rgba(255,255,255,.85)}
.stat,.card{border-radius:1.6rem;border:2px solid var(--line)}.stat{text-align:center}.stat b{color:var(--accent)}
input,select,button,.badge,.note{border-radius:99px}.note{border-radius:1rem}
"""


def frame(body: str, nav: str = "", head: str = "", extra_css: str = "") -> str:
    """`body`, `nav` and `head` are HTML: callers escape anything that did not come from this code."""
    phase = f"--t:-{time.time() % 1584:.2f}s"  # keeps animations in step when a page reloads itself
    return (
        "<!doctype html><html lang=en><head><meta charset=utf-8>"
        "<meta name=viewport content='width=device-width,initial-scale=1'>"
        f"<title>SamjhoAI</title><link rel=icon href=\"{FAVICON}\">{head}<style>{CSS}{extra_css}</style></head>"
        f"<body style='{phase}'><header><div>{SMALL}"
        "<section><h1>SamjhoAI</h1><p>Roman Urdu + English support agent (demo shop, made-up data)</p></section>"
        f"<nav>{nav}</nav></div></header><main>{HERO}{body}</main></body></html>"
    )


def stat(value: object, label: str, tone: str = "") -> str:
    return f"<div class='stat {tone}'><b>{value}</b><span>{label}</span></div>"
