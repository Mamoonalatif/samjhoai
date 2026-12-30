"""Act only if spelling variants of the request lead to the same tool and arguments."""
from dataclasses import dataclass

from .agent import Agent
from .perturb import variants

K = 8


@dataclass
class Decision:
    action: tuple  # (intent, order_id)
    agreement: float
    confidence: float


def decide(agent: Agent, text: str, k: int = K, seed: int = 0, mode: str = "both") -> Decision:
    predictions = agent.predict_many([text, *variants(text, k, seed, mode)])
    action, confidence = predictions[0]
    agreement = sum(p[0] == action for p in predictions[1:]) / k if k else 1.0
    return Decision(action, agreement, confidence)
