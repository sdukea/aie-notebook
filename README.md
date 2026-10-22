<div align="center">

# AI Engineering

**Building AI systems that can be explained, tested, and trusted.**

A working record of implementations, experiments, and engineering notes across four disciplines of applied AI.

[Tracks](#research-tracks) · [Method](#method) · [Standards](#engineering-standards) · [Career Routes](#career-routes) · [Progress](#progress-ledger) · [Reference](#reference)

</div>

---

## Abstract

Most AI tutorials end when the demo runs. This repository starts there.

It follows the [AI Engineering from Scratch](https://aiengineeringfromscratch.com/learning-paths) curriculum, four core paths and six career routes, and treats each lesson as a hypothesis to be built, measured, and written up. Every entry is expected to answer three questions:

1. **What mechanism is being implemented**, and why does it behave the way it does?
2. **What evidence shows it works**, and where does it fail?
3. **What would change the design**, given cost, latency, or risk constraints?

The goal is not completed lessons. It is a body of reproducible work that demonstrates engineering judgment.

---

## Research Tracks

The curriculum spans one discipline in four views: the system, the foundation beneath it, the way it is built, and the reason it is built.

| # | Track | Core question | Guided path |
|:-:|---|---|---|
| **01** | [Building and Deploying AI Applications](#01--building-and-deploying-ai-applications) | How does a model become a dependable application? | 12 lessons · 780 min |
| **02** | [Software Engineering Fundamentals](#02--software-engineering-fundamentals) | What must be true of the software around the model? | 13 lessons · 730 min |
| **03** | [Agent-Assisted Engineering](#03--agent-assisted-engineering) | How do coding agents contribute without eroding correctness? | 16 lessons · 900 min |
| **04** | [Product Judgment and Delivery](#04--product-judgment-and-delivery) | Is this the right thing to build, and did it help? | 8 lessons · 550 min |

*Lesson minutes are guided lesson time only. They exclude independent projects, foundation work, and professional experience.*

### 01 · Building and Deploying AI Applications
`interfaces → grounding → evaluation → production`

The application is the whole system around the model, not the model call.

| Stage | Competency | Evidence of mastery |
|---|---|---|
| Interface | Model interaction contracts | Bounded requests with explicit inputs, outputs, and failure behavior |
| Contracts | Structured generation | Output that is parsed and validated before it reaches application code |
| Grounding | Evidence representation | Embeddings and context placement the model can actually use |
| Retrieval | Ingestion, ranking, citation, freshness | A retrieval loop that surfaces stale or missing evidence |
| Evidence | Behavioral evaluation gates | Versioned cases, scored outcomes, regression gates |
| Operation | Serving, release, recovery, cost | Observed behavior under real traffic and controlled failure |

### 02 · Software Engineering Fundamentals
`application → data → architecture → assurance → operation`

Coding agents reduce typing, not engineering judgment. This track builds the judgment.

| Stage | Competency | Evidence of mastery |
|---|---|---|
| Application | End-to-end delivery | Request handling, streaming, persistence, fallbacks, health checks, deployment |
| Data | Lifecycle and storage | Representations chosen from access patterns, with validation and versioning |
| Architecture | Boundaries | Explicit inputs, outputs, errors, permissions, and state per component |
| Assurance | Secure and resilient systems | Audit of secrets, permissions, dependencies, and release evidence |
| Operation | Service ownership | Service objectives, runbooks, evidence-based incident response |

### 03 · Agent-Assisted Engineering
`frame → plan → delegate → verify → improve`

An agent is useful when task, context, tools, feedback, and stop condition form a dependable harness.

| Stage | Competency | Evidence of mastery |
|---|---|---|
| Frame | Task framing | Scope, constraints, permissions, evidence, stopping rule |
| Plan | Evidence-based planning | Repository inspected before the smallest coherent change is proposed |
| Harness | Agent workbench | Loop, context boundary, tools, transcript, termination policy |
| Context | Instructions and memory | Durable guidance at the correct scope; observable runtime state |
| Feedback | Runtime feedback | Compiler, test, and browser evidence fed into the next decision |
| Verify | Verification and review | Behavior proven independently of the agent's own completion claim |
| Delegate | Isolated delegation | Bounded work split without shared ambiguous ownership |
| Improve | Durable improvement | Corrections converted into tests, instructions, and tooling |

### 04 · Product Judgment and Delivery
`outcome → evidence → risk → metrics → feedback`

Decide what outcome matters before producing output.

| Stage | Competency | Evidence of mastery |
|---|---|---|
| Outcome | Outcomes before output | The changed state defined before features are discussed |
| Observe | Workflow discovery | Exceptions, handoffs, and hidden labor documented |
| Risk | Assumptions and risk | The riskiest assumption identified and tested |
| Slice | Testable slices | Smallest end-to-end change that yields decision-quality evidence |
| Specify | Executable specifications | Acceptance criteria that are observable and preserve judgment |
| Measure | Success metrics | Leading, guardrail, and operational measures linked to outcomes |
| Stage | Release strategy | Prototype, pilot, or production matched to the evidence needed |
| Own | Feedback ownership | A named owner for reading signal, deciding, and changing the system |

---

## Method

Every project follows the same loop.

```
 Understand ──▶ Implement ──▶ Evaluate ──▶ Document ──▶ Iterate
     ▲                                                      │
     └──────────────────────────────────────────────────────┘
```

| Phase | Practice |
|---|---|
| **Understand** | State the concept and the system constraints before writing code. |
| **Implement** | Build the mechanism itself instead of relying only on a library abstraction. |
| **Evaluate** | Test with experiments and representative failure cases, including one deliberately broken behavior to confirm the check can fail. |
| **Document** | Record design decisions, trade-offs, and limitations. |
| **Iterate** | Change the system on evidence, then rerun the affected cases. |

---

## Engineering Standards

| Standard | What it means here |
|---|---|
| **Defined scope** | Each project states its problem and its boundaries up front. |
| **Reproducibility** | Documented setup that works from a clean environment. |
| **Appropriate tests** | Tests and evaluations matched to the system's actual risk. |
| **Explicit decisions** | Architectural choices recorded with the alternatives considered. |
| **Measured performance** | Latency, cost, and quality reported with numbers where relevant. |
| **Honest limits** | Known limitations and open problems listed, not hidden. |
| **Labeled evidence** | Real and simulated results are marked as such. |

Rigor scales with stakes. Prototypes can be light. Anything approaching production is held to correctness, maintainability, reliability, and cost.

---

## Career Routes

The four tracks provide shared foundations. Six specialist routes then sequence the same lessons around the work you want to be capable of doing. Choose by the work, not the title.

| Route | You would own | Lessons |
|---|---|---|
| **Customer AI Deployment** | Taking one real customer workflow from discovery to a measured pilot | 12 · 865 min |
| **Developer Experience and Education** | Making AI capabilities runnable and understandable for developers | 11 · 905 min |
| **AI Data Systems** | Ingestion, retrieval, data quality, and freshness behind AI features | 11 · 915 min |
| **Agent Systems Engineering** | Tool use, memory, orchestration, and runtime controls | 14 · 865 min |
| **LLM Product Engineering** | Grounded, evaluated, cost-aware model behavior in a product | 12 · 885 min |
| **AI Evaluation and Reliability** | Measuring failure, gating releases, operating AI systems | 12 · 750 min |

> **Note.** Routes are specialist overlays, not shortcuts. Completion builds evidence of practice; it does not guarantee a job. Each route lists what it does *not* cover, such as domain expertise, live on-call experience, and production scale, which must be earned elsewhere.

---

## Shared Delivery Practice

One portfolio project carries through all four tracks. It is expected to show:

- **Direction:** a task brief, context sources, tool permissions, stop conditions, and a handoff.
- **Independent verification:** output inspected against acceptance criteria, with review findings, fixes, and remaining limits recorded.
- **A product decision:** a simpler baseline compared, outcomes, latency, and cost measured (including retries and human review), and a stated call to continue, change, or stop.
- **A second iteration:** user feedback or an incident drill turned into an owned fix, with affected cases rerun.

---

## Progress Ledger

Status reflects completed implementations, experiments, and written analysis, not lessons read.

| Track | Implemented | Evaluated | Documented | Notes |
|---|:-:|:-:|:-:|---|
| 01 · AI Applications | ☐ | ☐ | ☐ | |
| 02 · Software Fundamentals | ☐ | ☐ | ☐ | |
| 03 · Agent-Assisted Engineering | ☐ | ☐ | ☐ | |
| 04 · Product Judgment | ☐ | ☐ | ☐ | |

Each entry links to its code, its evaluation results, and its write-up.

---

## Reference

- [Learning Paths](https://aiengineeringfromscratch.com/learning-paths) · the curriculum this repository follows
- [Roadmap](https://aiengineeringfromscratch.com/roadmap) · [Catalog](https://aiengineeringfromscratch.com/catalog)
- [Source repository](https://github.com/rohitg00/ai-engineering-from-scratch) · open source, free
- [Career practice guide](https://github.com/rohitg00/ai-engineering-from-scratch/blob/main/learning-paths/CAREER-PRACTICE.md)

<div align="center">

<sub>Understand the mechanism · Measure the behavior · Document the decision</sub>

</div>
