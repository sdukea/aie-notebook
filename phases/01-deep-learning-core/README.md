# Phase 1 · Rebuild deep learning core — Week 1

Redo all of AIEFS Phase 03 from Lesson 01, except JAX (~15 h, so Day 7 is used too). Don't move to the next day until that day's check passes.

| Day | Work | Check before moving on | Done |
|:-:|---|---|:-:|
| 1 | 3Blue1Brown warm-up (*Gradient descent*, *Backpropagation calculus*) · L01 Perceptron · L02 Multi-Layer Networks and Forward Pass | NumPy forward pass with every array's shape written next to it | ☐ |
| 2 | L03 Backpropagation from Scratch (gradients of a 2-layer net on paper first) | Gradients match finite differences | ☐ |
| 3 | L04 Activation Functions · L05 Loss Functions | Softmax + cross-entropy gradient by hand (ŷ − y) | ☐ |
| 4 | L06 Optimizers (SGD, momentum, Adam, AdamW) · L07 Regularization | Why Adam needs bias correction; why AdamW decouples weight decay | ☐ |
| 5 | L08 Weight Initialization · L09 LR schedules | Why all-zero weights fail; what warmup fixes | ☐ |
| 6 | L10 Build Your Own Mini Framework | Train a small MLP using only your framework | ☐ |
| 7 | L11 Intro to PyTorch · L13 Debugging Neural Networks · `/check-understanding 3` | Rewrite the Day 6 MLP in PyTorch in < 30 min | ☐ |

- **Skip:** L12 JAX.
- **Optional:** Karpathy's micrograd video, only if L03 still feels shaky.
- **If math blocks you:** go back to the one Phase 01 lesson you need, not the whole phase.
