"""Wrong-action rate against coverage, on phrasings and spellings the agent was not trained on."""
import json
import random
from pathlib import Path

import numpy as np

from .agent import Agent
from .corpus import INTENTS, TEMPLATES
from .gate import K, decide
from .perturb import perturb

ACTIONS = ("order_status", "cancel_order", "refund", "complaint", "policy")
METHODS = ("single pass", "self-reported confidence", "consistency gate", "gate x confidence",
           "ablation: word variants only", "ablation: letter variants only", "ablation: 3 variants")
COVERAGES = (0.5, 0.7, 0.9)
ALL_KNOWN = 1.0


def fill(template: str, rng: random.Random) -> tuple[str, str | None]:
    order = str(rng.randrange(1000, 999999)) if "{id}" in template else None
    return (template.replace("{id}", order) if order else template), order


def make_split(seed: int, per_template: int = 4, noise: float = 0.5):
    """Half of each intent's templates train the agent; the other half are only seen at test time."""
    rng = random.Random(seed)
    train, test = [], []
    for intent in INTENTS:
        order = rng.sample(TEMPLATES[intent], len(TEMPLATES[intent]))
        half = len(order) // 2
        for template in order[:half]:
            train += [(fill(template, rng)[0], intent) for _ in range(per_template)]
        for template in order[half:]:
            for _ in range(per_template):
                text, number = fill(template, rng)
                test.append((perturb(text, rng, noise), (intent, number)))
    return train, test


def aurc(scores: np.ndarray, wrong: np.ndarray) -> float:
    order = np.argsort(-scores, kind="stable")
    s, w = scores[order], wrong[order].astype(float)
    for t in np.unique(s):
        w[s == t] = w[s == t].mean()
    return float((np.cumsum(w) / np.arange(1, len(w) + 1)).mean())


def error_at(scores: np.ndarray, wrong: np.ndarray, coverage: float) -> float:
    """Expected wrong share among the top `coverage`, breaking ties at random."""
    need = max(1, round(coverage * len(scores)))
    cut = np.sort(scores)[::-1][need - 1]
    above, tied = scores > cut, scores == cut
    return float((wrong[above].sum() + (need - above.sum()) * wrong[tied].mean()) / need)


def one_run(seed: int) -> dict:
    train, test = make_split(seed)
    agent = Agent([t for t, _ in train], [i for _, i in train])
    scores: dict[str, list] = {m: [] for m in METHODS}
    wrong = []
    for text, (intent, number) in test:
        full = decide(agent, text, K, seed)
        predicted = full.action
        if predicted[0] == "handover":
            continue  # the agent hands over by itself: no action to gate
        # a wrong action: any tool other than the right one, or the right tool on the wrong order
        wrong.append(predicted != (intent, number))
        scores["single pass"].append(ALL_KNOWN)
        scores["self-reported confidence"].append(full.confidence)
        scores["consistency gate"].append(full.agreement)
        scores["gate x confidence"].append(full.agreement * full.confidence)
        for name, k, mode in (("ablation: word variants only", K, "words"),
                              ("ablation: letter variants only", K, "letters"),
                              ("ablation: 3 variants", 3, "both")):
            scores[name].append(decide(agent, text, k, seed, mode).agreement)
    wrong_array = np.array(wrong)
    out = {"test messages": len(test), "actions proposed": len(wrong)}
    for m in METHODS:
        s = np.array(scores[m])
        out[m] = {"aurc": aurc(s, wrong_array),
                  **{f"error@{c}": error_at(s, wrong_array, c) for c in COVERAGES}}
    return out


def run(out: Path, seeds: int = 20) -> str:
    runs = [one_run(s) for s in range(seeds)]
    base = np.array([r["self-reported confidence"]["aurc"] for r in runs])
    result = {"seeds": seeds, "methods": {}}
    lines = [f"SYNTHETIC data. {seeds} template splits, about {runs[0]['test messages']} test messages each. "
             "Error = share of proposed actions that are wrong, at a given share of actions kept.", "",
             "| method | AURC (lower is better) | error at 50% | error at 70% | error at 90% | "
             "splits beating confidence |", "|---|---|---|---|---|---|"]
    for m in METHODS:
        row = {k: [float(np.mean([r[m][k] for r in runs])), float(np.std([r[m][k] for r in runs]))]
               for k in runs[0][m]}
        row["beats confidence"] = int((np.array([r[m]["aurc"] for r in runs]) < base).sum())
        result["methods"][m] = row
        cells = " | ".join(f"{row[k][0]:.3f} ± {row[k][1]:.3f}"
                           for k in ["aurc", *[f"error@{c}" for c in COVERAGES]])
        lines.append(f"| {m} | {cells} | {row['beats confidence']}/{seeds} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.json").write_text(json.dumps(result, indent=1), "utf-8")
    text = "\n".join(lines) + "\n"
    (out / "results.md").write_text(text, "utf-8")
    return text
