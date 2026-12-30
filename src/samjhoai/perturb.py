"""Spelling variants of Roman Urdu. There is no standard spelling, so a robust agent should not care."""
import random
import re

VARIANTS = [
    ("hai", "hy", "he", "h"), ("nahi", "nhi", "nai", "nahin"), ("kya", "kia", "kiya"),
    ("mera", "mra", "meraa"),
    ("mujhe", "mjhe", "muje", "mujhay"), ("paise", "pesay", "paisay", "pese"), ("wapas", "wapis", "vapas"),
    ("kar", "kr"), ("karo", "kro"), ("karna", "krna"), ("dein", "den", "dain"), ("kahan", "kaha", "khan"),
    ("kab", "kub"), ("chahiye", "chahye", "chaiye", "chahie"), ("bhej", "bhaij"), ("aap", "ap"),
    ("ka", "ke"), ("mein", "me", "mai"), ("please", "plz", "pls"), ("order", "ordr", "oder"),
]
LOOKUP = {word: [v for v in group if v != word] for group in VARIANTS for word in group}
CHARS = [("q", "k"), ("w", "v"), ("ee", "i"), ("oo", "u"), ("aa", "a"), ("ph", "f"), ("y", "i")]


def _letters(word: str, rng: random.Random) -> str:
    choices = [(a, b) for a, b in CHARS if a in word]
    if choices and rng.random() < 0.6:
        a, b = rng.choice(choices)
        return word.replace(a, b, 1)
    vowels = [i for i in range(1, len(word) - 1) if word[i] in "aeiou"]
    if vowels:  # people drop or double vowels
        i = rng.choice(vowels)
        return word[:i] + word[i + 1 :] if rng.random() < 0.6 else word[:i] + word[i] + word[i:]
    return word


def perturb(text: str, rng: random.Random, rate: float = 0.5, mode: str = "both") -> str:
    """One variant. Words containing digits (order numbers, amounts) are never changed."""
    out = []
    for word in re.findall(r"\S+", text.lower()):
        if any(c.isdigit() for c in word) or rng.random() > rate:
            out.append(word)
        elif mode in ("both", "words") and word in LOOKUP:
            out.append(rng.choice(LOOKUP[word]))
        elif mode in ("both", "letters") and len(word) > 3:
            out.append(_letters(word, rng))
        else:
            out.append(word)
    return " ".join(out)


def variants(text: str, k: int, seed: int = 0, mode: str = "both") -> list[str]:
    rng = random.Random(f"{seed}:{text}")
    return [perturb(text, rng, mode=mode) for _ in range(k)]
