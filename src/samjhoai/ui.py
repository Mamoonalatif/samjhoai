# ruff: noqa: E501  (markup and styles read better unwrapped)
"""Shared page frame: logo, animated 3D header and styles. Pure CSS and SVG: no scripts, no external assets."""

import time

LOGO = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64' width='64' height='64'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#10b981'/><stop offset='1' stop-color='#0ea5e9'/></linearGradient></defs><rect width='64' height='64' rx='15' fill='url(#g)'/><path fill='none' stroke='#fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M13 17h38v24H30l-11 9v-9h-6z'/><path fill='none' stroke='#fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M23 29h.1M32 29h.1M41 29h.1'/></svg>"""
SMALL = LOGO.replace("width='64' height='64'", "width='40' height='40'", 1)
FAVICON = "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64' width='64' height='64'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='%2310b981'/><stop offset='1' stop-color='%230ea5e9'/></linearGradient></defs><rect width='64' height='64' rx='15' fill='url(%23g)'/><path fill='none' stroke='%23fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M13 17h38v24H30l-11 9v-9h-6z'/><path fill='none' stroke='%23fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M23 29h.1M32 29h.1M41 29h.1'/></svg>"
HERO = """<section class=hero><figure class=pal><span>Ji, batayein!</span><svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 160 180' width='160' height='180' role='img' aria-label='Samjhu the SamjhoAI robot'><ellipse cx='80' cy='170' rx='40' ry='7' fill='#000' opacity='.25'/><g><animateTransform attributeName='transform' type='translate' values='0 0;0 -6;0 0' dur='3s' repeatCount='indefinite'/><rect x='48' y='104' width='64' height='50' rx='20' fill='#059669'/><rect x='62' y='116' width='36' height='22' rx='8' fill='#fff' opacity='.9'/><circle cx='80' cy='127' r='5' fill='#059669'><animate attributeName='r' values='4;7;4' dur='1.6s' repeatCount='indefinite'/></circle><circle cx='38' cy='124' r='10' fill='#059669'/><circle cx='122' cy='124' r='10' fill='#059669'/><rect x='24' y='50' width='12' height='28' rx='6' fill='#059669'/><rect x='124' y='50' width='12' height='28' rx='6' fill='#059669'/><rect x='32' y='30' width='96' height='76' rx='30' fill='#f8fafc'/><rect x='44' y='46' width='72' height='42' rx='19' fill='#111827'/><g fill='#7df9ff'><ellipse cx='62' cy='66' rx='7' ry='9'/><ellipse cx='98' cy='66' rx='7' ry='9'/><animate attributeName='opacity' values='1;1;0;1' keyTimes='0;0.94;0.97;1' dur='4s' repeatCount='indefinite'/></g><path d='M70 79q10 7 20 0' fill='none' stroke='#7df9ff' stroke-width='3' stroke-linecap='round'/><path d='M28 62C26 22 52 12 80 12s54 10 52 50' fill='none' stroke='#0f766e' stroke-width='8'/><rect x='18' y='52' width='18' height='30' rx='9' fill='#10b981'/><rect x='124' y='52' width='18' height='30' rx='9' fill='#10b981'/><path d='M26 80q2 24 34 22' fill='none' stroke='#0f766e' stroke-width='4'/><circle cx='62' cy='102' r='6' fill='#0f766e'/><g><path d='M112 118h40v26h-22l-10 9v-9h-8z' fill='#fff'/><path d='M121 131h.1M132 131h.1M143 131h.1' stroke='#059669' stroke-width='6' stroke-linecap='round'/></g></g></svg><figcaption>Samjhu</figcaption></figure><div class=words><h3>Samajh aaye to jawab, warna staff</h3><span class=badge>Roman Urdu + English</span><span class=badge>Refunds need a person</span><span class=badge>Hands over when unsure</span></div><div class=scene aria-hidden=true><div class=world><span class='ring r1'></span><span class='ring r2'></span><b class=say style='transform:translate3d(92px,-44px,0px)'><u>Salam!</u></b><b class=say style='transform:translate3d(46px,6px,80px)'><u>Order 1001?</u></b><b class=say style='transform:translate3d(-46px,44px,80px)'><u>Refund</u></b><b class=say style='transform:translate3d(-92px,-44px,0px)'><u>Hello</u></b><b class=say style='transform:translate3d(-46px,6px,-80px)'><u>Shukriya</u></b><b class=say style='transform:translate3d(46px,44px,-80px)'><u>Kahan hai?</u></b></div></div></section>"""
CSS = """
:root{--bg:#f6f7f9;--card:#fff;--ink:#111827;--muted:#6b7280;--line:#e5e7eb;--accent:#10b981;--ok:#047857;--ok-bg:#ecfdf5;--warn:#b45309;--warn-bg:#fffbeb;--bad:#b91c1c;--bad-bg:#fef2f2}
@media (prefers-color-scheme:dark){:root{--bg:#0f1115;--card:#171a21;--ink:#e5e7eb;--muted:#9ca3af;--line:#2a2f3a;--accent:#10b981;--ok:#34d399;--ok-bg:#0c2a21;--warn:#fbbf24;--warn-bg:#2b210a;--bad:#f87171;--bad-bg:#2d1315}}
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
