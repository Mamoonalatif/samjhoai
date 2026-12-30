"""The synthetic shop: orders, tickets, refund approvals and policy retrieval."""
from dataclasses import dataclass, field
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer

from .agent import Agent
from .corpus import INTENTS, NEEDS_ORDER, TEMPLATES
from .gate import decide

POLICY_FILE = Path(__file__).parent / "policies" / "shop.md"
MIN_AGREEMENT, MIN_CONFIDENCE = 0.75, 0.4


class Policies:
    def __init__(self, path: Path = POLICY_FILE):
        self.sections = [s.strip() for s in path.read_text("utf-8").split("\n## ")[1:]]
        self.vectors = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
        self.matrix = self.vectors.fit_transform(self.sections)

    def search(self, question: str) -> str | None:
        scores = (self.matrix @ self.vectors.transform([question]).T).toarray().ravel()
        best = scores.argmax()
        return self.sections[best] if scores[best] > 0.05 else None


def default_agent() -> Agent:
    pairs = [(t.replace("{id}", "1234"), i) for i in INTENTS for t in TEMPLATES[i]]
    return Agent([t for t, _ in pairs], [i for _, i in pairs])


@dataclass
class Shop:
    agent: Agent = field(default_factory=default_agent)
    policies: Policies = field(default_factory=Policies)
    orders: dict = field(default_factory=lambda: {"1001": "packed", "1002": "shipped", "1003": "delivered"})
    tickets: list = field(default_factory=list)
    refunds: dict = field(default_factory=dict)  # order -> "pending" | "approved" | "rejected"
    handovers: list = field(default_factory=list)

    def _handover(self, message: str, why: str) -> dict:
        self.handovers.append({"message": message, "why": why})
        return {"kind": "handover", "reply": "Main aap ko staff se connect kar raha hoon. (Handing over.)"}

    def handle(self, message: str) -> dict:
        d = decide(self.agent, message)
        intent, order = d.action
        if intent == "handover":
            return self._handover(message, "outside what the bot may do")
        if d.agreement < MIN_AGREEMENT or d.confidence < MIN_CONFIDENCE:
            return self._handover(message, f"unsure ({intent}, agreement {d.agreement:.2f})")
        if intent in NEEDS_ORDER:
            if order is None:
                return {"kind": "ask", "reply": "Apna order number bata dein. (What is your order number?)"}
            if order not in self.orders:
                return {"kind": "ask", "reply": f"Order {order} nahi mila. Number check kar lein."}
        if intent == "order_status":
            return {"kind": intent, "reply": f"Order {order}: {self.orders[order]}."}
        if intent == "cancel_order":
            if self.orders[order] != "packed":
                return self._handover(message, f"cannot cancel an order that is {self.orders[order]}")
            self.orders[order] = "cancelled"
            return {"kind": intent, "reply": f"Order {order} cancel ho gaya."}
        if intent == "refund":
            self.refunds.setdefault(order, "pending")
            return {"kind": intent, "reply": f"Refund request {order}: {self.refunds[order]}. "
                                             "Staff ki manzoori zaroori hai."}
        if intent == "complaint":
            self.tickets.append(message)
            return {"kind": intent, "reply": f"Shikayat darj ho gayi. Ticket #{len(self.tickets)}."}
        answer = self.policies.search(message)
        return {"kind": "policy", "reply": answer} if answer else self._handover(message, "no policy found")

    def decide_refund(self, order: str, approve: bool) -> bool:
        if self.refunds.get(order) != "pending":
            return False
        self.refunds[order] = "approved" if approve else "rejected"
        return True
