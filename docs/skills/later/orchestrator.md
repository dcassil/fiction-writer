# Adaptive orchestrator

Deferred in v2.1. With seven lightweight capabilities the author or a short script can route by hand; build this only when manual routing becomes the bottleneck.

## Vision
Coordinate a collaborative writing environment, not a rigid pipeline. Select the few capabilities that improve the task and leave the writer free to create.

## Ideas
A rotating lead depending on task. Independent candidate generation, narrow consultations, context specialists, character simulations, blind readers and critics. Support single-model use, multi-model adapters and optional escalation. Keep role instructions short, positive and example-rich; analysis may use stricter rules in its own context. More agents and higher reasoning are not automatically better.

## Proposed design
Task classification -> select lead and optional skills -> assemble role-specific context -> execute bounded collaboration -> lead integrates -> optional checks -> commit versioned results and record useful feedback. Prefer solo for routine writing, one partner for tricky fragments, and independent reviews for pivotal scenes. No mandatory universal gates. Set turn/token/cost budgets and stop when no meaningful improvement remains. Keep provider adapters, configuration and file-writing permissions separate from creative prompts. Log prompt/harness/model, candidate decisions and outcomes for experiments. Do not claim model rankings before testing; adapt routing to task, results and author preference.

See [multi-agent interactions](../../MULTI-AGENT.md) for message contracts, dialogue/debate examples and runtime semantics.
