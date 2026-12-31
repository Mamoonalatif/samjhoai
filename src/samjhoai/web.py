# ruff: noqa: E501  (markup reads better unwrapped)
"""Local web chat plus a staff page for refund approval (protected by a token printed at start)."""

import secrets
from html import escape
from typing import Annotated

from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse

from .gate import decide
from .shop import Shop
from .ui import frame, stat

QUICK = (
    "mera order 1001 kahan hai?",
    "refund chahiye order 1003",
    "what is your return policy",
    "order 1002 cancel kar do",
)
CSS = """
.layout{display:grid;grid-template-columns:2fr 1fr;gap:1rem;align-items:start}
.chat{display:flex;flex-direction:column;gap:.5rem;min-height:18rem;max-height:60vh;overflow:auto}
.msg{max-width:80%;padding:.55rem .85rem;border-radius:1rem;background:var(--bg);white-space:pre-wrap}
.me{align-self:flex-end;background:var(--accent);color:#fff;border-bottom-right-radius:.25rem}
.bot{align-self:flex-start;border-bottom-left-radius:.25rem}
.why{align-self:flex-start;display:flex;gap:.35rem;flex-wrap:wrap;margin-top:-.25rem}
.send{display:flex;gap:.5rem;margin-top:.75rem}.send input{flex:1}
.chips{display:flex;gap:.4rem;flex-wrap:wrap;margin-top:.6rem}.chips button{font-weight:400;font-size:.85rem}
@media (max-width:48rem){.layout{grid-template-columns:1fr}}
"""


def bubble(turn: dict) -> str:
    handed = turn["kind"] == "handover"
    return (
        f"<div class='msg me'>{escape(turn['message'])}</div><div class='msg bot'>{escape(turn['reply'])}</div>"
        f"<div class=why><span class='badge {'warn' if handed else 'ok'}'>{'handed over' if handed else 'answered'}</span>"
        f"<span class=badge>read as {escape(turn['intent'])}</span>"
        f"<span class=badge>spellings agree {turn['agreement']:.0%}</span>"
        f"<span class=badge>confidence {turn['confidence']:.2f}</span></div>"
    )


def create_app(shop: Shop | None = None, token: str | None = None) -> FastAPI:
    app, shop, token = FastAPI(title="SamjhoAI"), shop or Shop(), token or secrets.token_urlsafe(16)
    app.state.token = token
    history: list[dict] = []

    @app.get("/", response_class=HTMLResponse)
    def chat_page():
        turns = "".join(bubble(t) for t in history[-20:]) or (
            "<div class=empty>Ask about an order, a refund or a policy, in Roman Urdu or English.</div>"
        )
        chips = "".join(
            f"<form method=post action=/chat><input type=hidden name=message value='{escape(q)}'>"
            f"<button class=ghost>{escape(q)}</button></form>"
            for q in QUICK
        )
        orders = "".join(f"<tr><td>{escape(o)}</td><td>{escape(s)}</td></tr>" for o, s in shop.orders.items())
        body = (
            f"<div class=layout><section class=card><div class=chat>{turns}<span id=end></span></div>"
            "<form class=send method=post action=/chat>"
            "<input name=message maxlength=500 required autocomplete=off placeholder='Likhein / type here'>"
            f"<button>Send</button></form><div class=chips>{chips}</div></section>"
            f"<aside class=card><b>Demo orders</b><table><tr><th>Order</th><th>Status</th></tr>{orders}</table>"
            "<p class=muted>The shop and all data are made up. Under each reply is what the agent understood "
            "and how sure it was.</p></aside></div>"
        )
        return frame(body, extra_css=CSS)

    @app.post("/chat")
    def chat(message: Annotated[str, Form(max_length=500)]):
        d = decide(shop.agent, message)
        result = shop.handle(message)
        history.append(
            {
                "message": message,
                **result,
                "intent": d.action[0],
                "agreement": d.agreement,
                "confidence": d.confidence,
            }
        )
        return RedirectResponse("/#end", status_code=303)

    @app.get("/staff", response_class=HTMLResponse)
    def staff(key: str = ""):
        if not secrets.compare_digest(key, token):
            raise HTTPException(403)
        tones = {"pending": "warn", "approved": "ok", "rejected": "bad"}
        refunds = ""
        for order, status in shop.refunds.items():
            buttons = (
                ""
                if status != "pending"
                else (
                    "<span class=right></span><button name=do value=approve>Approve</button>"
                    "<button class=ghost name=do value=reject>Reject</button>"
                )
            )
            refunds += (
                f"<form class='card row' method=post action=/refund><b>Order {escape(order)}</b>"
                f"<span class='badge {tones[status]}'>{status}</span><input type=hidden name=key value='{token}'>"
                f"<input type=hidden name=order value='{escape(order)}'>{buttons}</form>"
            )
        rows = "".join(
            f"<tr><td>{escape(h['message'])}</td><td class=muted>{escape(h['why'])}</td></tr>"
            for h in shop.handovers
        )
        refunds = refunds or "<div class='card empty'>No refund requests.</div>"
        pending = sum(s == "pending" for s in shop.refunds.values())
        body = (
            "<div class=stats>"
            + stat(pending, "refunds waiting", "warn" if pending else "")
            + stat(len(shop.handovers), "handed to staff")
            + stat(len(shop.tickets), "complaint tickets")
            + f"</div><h2>Refunds</h2>{refunds}"
            "<h2>Handed over to a person</h2><div class=card><table><tr><th>Message</th><th>Why</th></tr>"
            f"{rows}</table></div>"
        )
        return frame(body, nav="<a href='/'>Customer chat</a>", extra_css=CSS)

    @app.post("/refund")
    def refund(key: Annotated[str, Form()], order: Annotated[str, Form()], do: Annotated[str, Form()]):
        if not secrets.compare_digest(key, token):
            raise HTTPException(403)
        if not shop.decide_refund(order, do == "approve"):
            raise HTTPException(404)
        return RedirectResponse(f"/staff?key={token}", status_code=303)

    return app
