# Proposed multi-agent interactions — a writers' room

## Vision
Exploit complementary strengths without averaging away distinctive voice. Different models may be better at architecture, drafting, understanding subtext, inventing jokes, or translating a discovered comic premise into prose. Leadership is per task, not a permanent model ranking. One writer remains responsible for the integrated deliverable.

## Routing
No model is assigned to a role by name. Start every role on one model; the brand-level hunches from v2 now live in [research](RESEARCH.md) as hypotheses to test, because they date quickly and model names alone do not identify behaviour.

## Interaction patterns
In use from the start: 1, 2, 4, 5 and 7. For patterns 3 (debate) and 6 (character conversation), building is deferred but investigating is not: try both by hand early, with no infrastructure (experiments 004 and 005). Best-of-N tests selection among independent candidates; collaboration may produce ideas neither participant would reach alone. Both are measured against a single writer at equal cost before anything is built.
1. Independent alternatives: send the same task and relevant context to two or more agents without their peers' answers. Lead sees candidates after they are independently generated. Select, combine or reject; no vote required.
2. Consult at the point of need: while composing, the lead asks a narrow question about a difficult fragment, not for a wholesale chapter rewrite.
3. Debate (build deferred): collaborators offer concrete alternatives and reasons, challenge weaknesses, and answer specific objections. Lead may ask a second round, then chooses. No endless agreement loops.
4. Context specialist: one agent queries the [thread ledger](PLOT-THREADS.md) and canon for the threads and entities the scene touches, reads neighboring chapters/outlines, and reports constraints, character/plot movement, tone and relevant excerpts. It does not rewrite the lead's scene by default.
5. Independent reader: read sequentially with no outline, expected response or future knowledge. Report experienced effects before seeing the author's intent.
6. Character conversation (build deferred): role agents see the situation, their own state and previous visible turns. Exchange short lines/actions; allow interruption, silence, misinterpretation and topic drift. Novelist selects and reshapes material rather than transcribing blindly.
7. Candidate comparison: review two or more anonymized passages against relevant creative intent. Prefer concrete evidence and demonstrate alternatives; lead retains authority.

## Example — collaborative humor
Lead: Elliot has been explaining an experiment too long. Tessa needs to interrupt without seeming hostile.
Creative partner: treat the explanation as a personal inconvenience rather than attacking his science. "Elliot, I had plans for the rest of my twenties."
Continuity: this fits established deadpan delivery; the surrounding lines should not explain the joke.
Lead integrates:
> I turned the notebook around and started explaining the second return.
>
> Somewhere around the third diagram, Tessa put her coffee down.
>
> "Elliot, I had plans for the rest of my twenties."
>
> I turned the notebook back around.
Illustrative original sample, not accepted book canon. The partner can suggest a different comic mechanism rather than merely wording the lead's first idea.

## Example — independent characters (try by hand)
Four friends meet over fries. One is late, one has eaten the last fries, and others have different concerns. Give each role only the situation, character-specific background and visible conversation. An opening line ("Glad you could finally make it") goes to the arriving friend, who responds, and the group continues. The agent playing the late friend does not know the scene's desired emotional beat. The lead may retain a small exchange or use it as inspiration. Terminate on a meaningful beat or turn budget; avoid artificial endless banter.

## Message contract (proposed)
- Task envelope: task id, deliverable, scope, lead, role, purpose, context snapshot references, relevant samples, output expectation, budget and deadline/turn limit.
- Lead request: current passage, specific uncertainty, what must remain true, desired kind of help.
- Contributor response: role, candidate or observed effect, supporting excerpt, confidence where useful, implications; no unauthorized manuscript writes.
- Decision: selected candidate(s), reasons only as useful, unresolved dissent, accepted text/state updates.
- Reader responses are stored before exposing intent. Preserve model/harness version and prompt provenance for research.

## Runtime semantics
Use a coordinator with a task queue or simple local event log. Parallelize independent alternatives and continuity reads, serialize dependent dialogue and integration. Lead alone writes its deliverable; version/checkpoint before review and compare-and-swap on final integration. Retry transient failure within budget, deduplicate requests, retain partial candidates and fall back to a single writer on provider failure. Avoid crossing context boundaries or leaking spoilers into blind readers. Models receive least necessary file access. Do not permit subagents to recursively spawn unbounded teams.

## Escalation and stopping
Routine drafting: solo. Difficult fragment: one collaborator. Pivotal scene: independent alternatives and/or reader. Chapter: selective review, then the chapter update. Book-level arc: independent second architect and whole-book thread audit. Suggested initial budget: 1–2 consultation rounds per issue, extend only when a concrete unresolved concern justifies it. Stop when accepted constraints are met and the lead judges remaining feedback subjective or lower-value. Escalate high-impact authorial decisions, canon conflicts or unresolved tradeoffs to the author; do not ask approval for ordinary wording. Track cost and quality gains.

## Open questions
Does debate improve over independent best-of-N? How much context should the lead see? Do multiple models beat different prompts to the same model? Does agent simulation produce fresher dialogue than solo writing? Do alternate harnesses alter creative results? When does critique homogenize? How can routing learn from author acceptance without optimizing toward a narrow style?
