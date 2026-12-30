import random

import numpy as np
import pytest

from samjhoai.evaluate import error_at, make_split, one_run
from samjhoai.gate import decide
from samjhoai.perturb import perturb
from samjhoai.shop import Shop


@pytest.fixture(scope="module")
def shop():
    return Shop()


def test_perturbation_never_touches_numbers():
    rng = random.Random(0)
    assert all("123456" in perturb("mera order 123456 kahan hai", rng, rate=1.0) for _ in range(50))


def test_split_keeps_test_phrasings_out_of_training():
    train, test = make_split(0, per_template=1, noise=0)
    def strip(t):
        return "".join(c for c in t if not c.isdigit())

    assert not {strip(t) for t, _ in train} & {strip(t) for t, _ in test}


def test_status_and_refund_need_approval(shop):
    assert "shipped" in shop.handle("mera order 1002 kahan hai")["reply"]
    shop.handle("please refund 1003")
    assert shop.refunds["1003"] == "pending"
    assert shop.decide_refund("1003", True) and not shop.decide_refund("1003", True)


def test_missing_or_unknown_order_asks(shop):
    assert shop.handle("mera order kahan hai")["kind"] in ("ask", "handover")
    assert shop.handle("mera order 9999 kahan hai")["kind"] == "ask"


def test_disagreement_hands_over(shop, monkeypatch):
    monkeypatch.setattr("samjhoai.shop.MIN_AGREEMENT", 1.1)
    assert shop.handle("order 1001 cancel kar dein")["kind"] == "handover"
    assert shop.orders["1001"] == "packed"


def test_decision_is_deterministic(shop):
    assert decide(shop.agent, "order 1001 kab aye ga") == decide(shop.agent, "order 1001 kab aye ga")


def test_error_at_handles_ties():
    wrong = np.array([True, False, False, False])
    assert error_at(np.ones(4), wrong, 0.5) == pytest.approx(0.25)


def test_one_evaluation_run():
    out = one_run(1)
    assert 0 <= out["consistency gate"]["aurc"] <= 1 and out["actions proposed"] > 0


def test_web_staff_page_needs_token(shop):
    from fastapi.testclient import TestClient

    from samjhoai.web import create_app

    client = TestClient(create_app(shop, token="secret"))
    assert client.get("/staff").status_code == 403
    page = client.post("/chat", data={"message": "<script>alert(1)</script>"})
    assert "<script>" not in page.text
    assert client.post("/refund", data={"key": "x", "order": "1001", "do": "approve"}).status_code == 403
    assert client.get("/staff?key=secret").status_code == 200
