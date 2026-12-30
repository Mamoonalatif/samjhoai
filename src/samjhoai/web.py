"""Local web chat plus a staff page for refund approval (protected by a token printed at start)."""
import secrets
from html import escape
from typing import Annotated

from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse

from .shop import Shop

STYLE = "<style>body{font-family:system-ui;max-width:40rem;margin:2rem auto;padding:0 1rem}</style>"


def create_app(shop: Shop | None = None, token: str | None = None) -> FastAPI:
    app, shop, token = FastAPI(title="SamjhoAI"), shop or Shop(), token or secrets.token_urlsafe(16)
    app.state.token = token
    history: list[tuple[str, str]] = []

    @app.get("/", response_class=HTMLResponse)
    def chat_page():
        turns = "".join(f"<p><b>You:</b> {escape(q)}</p><p><b>Bot:</b> {escape(a)}</p>"
                        for q, a in history[-20:])
        return (f"<!doctype html><meta charset=utf-8><title>SamjhoAI</title>{STYLE}<h1>SamjhoAI</h1>"
                "<p>Synthetic demo shop. Orders 1001, 1002, 1003.</p>" + turns +
                "<form method=post action=/chat><input name=message maxlength=500 required size=40>"
                "<button>Send</button></form>")

    @app.post("/chat")
    def chat(message: Annotated[str, Form(max_length=500)]):
        history.append((message, shop.handle(message)["reply"]))
        return RedirectResponse("/", status_code=303)

    @app.get("/staff", response_class=HTMLResponse)
    def staff(key: str = ""):
        if not secrets.compare_digest(key, token):
            raise HTTPException(403)
        rows = "".join(
            f"<form method=post action=/refund><b>{escape(o)}</b> {s} "
            f"<input type=hidden name=key value='{token}'><input type=hidden name=order value='{escape(o)}'>"
            "<button name=do value=approve>Approve</button>"
            f"<button name=do value=reject>Reject</button></form>"
            for o, s in shop.refunds.items())
        waiting = "".join(f"<li>{escape(h['message'])} — {escape(h['why'])}</li>" for h in shop.handovers)
        return (f"<!doctype html><meta charset=utf-8>{STYLE}<h1>Refunds</h1>{rows}"
                f"<h1>Handovers</h1><ul>{waiting}</ul>")

    @app.post("/refund")
    def refund(key: Annotated[str, Form()], order: Annotated[str, Form()], do: Annotated[str, Form()]):
        if not secrets.compare_digest(key, token):
            raise HTTPException(403)
        if not shop.decide_refund(order, do == "approve"):
            raise HTTPException(404)
        return RedirectResponse(f"/staff?key={token}", status_code=303)

    return app
