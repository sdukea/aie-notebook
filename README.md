# aie-notebook

**Backprop → on-device LLM inference, in 14 weeks.**

My working notebook for an edge-leaning AI engineering roadmap: from-scratch implementations, check-question answers, and weekly notes. The plan itself lives in [the roadmap doc](https://claude.ai/artifact/CxUu3JUpMKJ8iKu1eyPf3M); this repo is where the work happens.

[Phases](#phases) · [Layout](#layout) · [Setup](#setup) · [Weekly rhythm](#weekly-rhythm) · [Resources](#resources)

---

## The plan in one paragraph

[AI Engineering from Scratch](https://github.com/rohitg00/ai-engineering-from-scratch) (AIEFS) is the main text, but only about half of it: ~160 of its ~340 hours. Transformers come first because everything else depends on them. Inference, quantization and edge deployment come right after, while the internals are fresh. Every phase ends with interview-style questions I should be able to answer out loud.

**Assumptions:** 1.5–2 h a day, 6 days a week (~9–12 h/week). Week 14 is a target, not a deadline. Projects (Folio, Pillow, CSF) and DSA practice run on their own tracks.

---

## Phases

A phase is done when its checks pass, not when its lessons are read.

| # | Phase | Weeks | Feeds | Status |
|:-:|---|:-:|---|:-:|
| 1 | [Rebuild deep learning core](phases/01-deep-learning-core/) | 1 | — | ☐ |
| 2 | [Transformers and LLMs from scratch](phases/02-transformers-llms/) | 2–4 | Folio | ☐ |
| 3 | [Inference and efficiency](phases/03-inference-efficiency/) · *edge track* | 5–6 | Folio, CSF | ☐ |
| 4 | [LLM application engineering](phases/04-llm-apps/) | 7–8 | Pillow | ☐ |
| 5 | [Evals](phases/05-evals/) | 9 | — | ☐ |
| 6 | [Agents and MCP](phases/06-agents-mcp/) | 10–11 | — | ☐ |
| 7 | [Fine-tuning and small models](phases/07-fine-tuning/) | 12 | — | ☐ |
| 8 | [Production and safety](phases/08-production-safety/) | 13 | — | ☐ |
| 9 | [Buffer and consolidation](phases/09-buffer/) | 14 | — | ☐ |

Each phase folder's README lists its AIEFS lessons, supplements and check questions.

**Skipped in AIEFS** (~150 h saved): 04 Computer Vision (except L15 and CNN basics), 06 Speech & Audio, 08 Generative AI, 09 RL (except reward modeling/RLHF), 15 Autonomous Systems, 16 Multi-Agent & Swarms, 18 Ethics & Safety (except security), 19 Capstones. 12 Multimodal is optional in Week 14.

---

## Layout

```
aie-notebook/
├── phases/
│   ├── 01-deep-learning-core/    # README (plan + checks), then code and notebooks
│   ├── 02-transformers-llms/
│   ├── ...
│   └── 09-buffer/
├── notes/
│   ├── weekly/                   # one Sunday note per week (copy TEMPLATE.md)
│   └── flashcards.md             # anything fumbled in a Day 6 check
└── pyproject.toml
```

Inside a phase, name files by lesson so they map back to AIEFS, e.g. `phases/01-deep-learning-core/l03_backprop.py` or `l10_mini_framework/`.

---

## Setup

Uses [uv](https://docs.astral.sh/uv/) and Python 3.12.

```bash
uv sync
```

```bash
uv run jupyter lab
```

Phase-specific dependencies (e.g. `transformers`, `llama-cpp-python`) get added with `uv add` when a phase needs them.

---

## Weekly rhythm

| Day | Do |
|---|---|
| 1–4 | AIEFS lessons. Run every from-scratch implementation, don't just read it. |
| 5 | The phase's supplement (Karpathy video, MIT lecture or blog posts). |
| 6 | Answer the check questions out loud, record it, turn fumbles into [flashcards](notes/flashcards.md). |
| Sunday | 15 minutes on a [weekly note](notes/weekly/TEMPLATE.md): what I learned and where it fits in Folio, Pillow or CSF. |

When a phase runs over, cut the supplement, not the check questions.

---

## Resources

| Role | Resource |
|---|---|
| Main text | [AI Engineering from Scratch](https://github.com/rohitg00/ai-engineering-from-scratch) |
| From-scratch builds | [Karpathy, Neural Networks: Zero to Hero](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ) |
| Big picture | Chip Huyen, *AI Engineering* (O'Reilly, 2025) |
| Edge / efficiency | [MIT 6.5940 TinyML and Efficient Deep Learning](https://efficientml.ai) |
| Evals | [Hamel Husain on evals](https://hamel.dev/blog/posts/evals/) · [Eugene Yan on LLM evaluators](https://eugeneyan.com/writing/llm-evaluators/) |
| Agents | [Anthropic engineering blog](https://www.anthropic.com/engineering) |
| Backup text | [Raschka, LLMs from Scratch](https://github.com/rasbt/LLMs-from-scratch) |

<div align="center">
<sub>Syon Duke Abraham</sub>
</div>
