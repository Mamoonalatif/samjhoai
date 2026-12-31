# SamjhoAI

![SamjhoAI, with its mascot Samjhu](docs/banner.svg)

[![CI](https://github.com/Mamoonalatif/samjhoai/actions/workflows/ci.yml/badge.svg)](https://github.com/Mamoonalatif/samjhoai/actions/workflows/ci.yml)

A support agent for Roman Urdu + English messages. It answers from policy text, checks and cancels orders,
files complaints, queues refunds for staff approval, and hands over when unsure. **The shop and all
messages are synthetic.**

## Screenshots

![Chat with the demo shop](docs/chat.png)

The chat from `samjhoai serve`, on the made-up demo shop. Under each reply is what the agent understood.

![Staff page with a pending refund and a handover](docs/staff.png)

The staff page: refunds wait for a person, and handed-over messages are listed.

## Problem

Customers mix languages and spell Roman Urdu however they like. A wrong action (cancelling the wrong
order) costs more than asking a person.

## Architecture

```mermaid
flowchart LR
  M[Message] --> V[8 spelling variants]
  M --> C[Intent classifier + order number rule]
  V --> C
  C --> G{variants agree and confident?}
  G -- no --> H[Hand over]
  G -- yes --> T[Tools: status, cancel, refund request, ticket, policy search]
  T --> S[Staff approves refunds]
```

## Method

The base agent is **not a language model**: a character n-gram logistic regression picks the intent and a
regular expression finds the order number. The consistency gate reruns it on spelling variants of the
message (numbers are never changed) and uses the share that agree as a trust score.

## Run it

```powershell
pip install -e ".[web,dev]"
pytest
samjhoai chat
samjhoai serve
samjhoai eval
```

## Results

Reproduce with `samjhoai eval` ([results/results.md](results/results.md)). 20 splits of the message
templates: the agent trains on half of each intent's phrasings and is tested on the other half with random
spellings. Error is the share of proposed actions that are wrong.

| method | AURC (lower is better) | error, keeping 50% | error, keeping 90% |
|---|---|---|---|
| act on everything | 0.449 | 0.449 | 0.449 |
| self-reported confidence | 0.328 ± 0.054 | 0.326 | 0.425 |
| **consistency gate** (the planned core idea) | 0.377 ± 0.072 | 0.359 | 0.419 |
| gate × confidence | 0.325 ± 0.056 | 0.320 | 0.418 |

- **The consistency gate does not beat the baseline.** It is better than confidence on only 2 of 20 splits.
- Multiplying the two wins on 13 of 20, by a margin far smaller than the spread. Treat it as no improvement.
- Ablations (word variants only, letter variants only, 3 variants) are all worse than the full gate.
- **The base agent is too weak to deploy:** 45% of the actions it proposes on unseen phrasings are wrong, and
  about one in three is still wrong in the most trusted half.

A likely reason: character n-grams already tolerate spelling changes, so variants rarely disagree unless the
classifier was unsure anyway, and they never expose a confident misreading such as a negation. The idea may
behave differently with a language model; that is untested.

## Limitations

- Synthetic messages from one author; no real customers, no language model, no multi-turn dialogue.
- Spelling variants are rule-made and also used to create the test noise, which favours the gate.
- Cancellation happens without staff approval (only for orders still `packed`). With this error rate, a real
  deployment should ask the customer to confirm.
- The web demo has no customer login: anyone using it can act on any order. Local use only.
- Not compared with RUTool or tarazu.

## Prior work

- [RUTool](https://github.com/amarabdulrehman/Roman-Urdu-Benchmark) benchmarks tool calling on Roman Urdu
  and Hinglish requests; it had published no results when checked in December 2026.
- "tarazu" (named in the project plan) was not found.
- Checking consistency under input perturbation is a known way to estimate uncertainty. Nothing here is
  claimed as new.

## Licence

MIT.
