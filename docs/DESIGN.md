# High-level architecture

## Components
A lightweight skill/plugin interface exposes creative operations to a host (ChatGPT, Claude Code, Codex, or a standalone CLI). A model-agnostic runtime, if experiments justify it, handles model adapters, role context, budgets and versioned project storage. Start with prompt cards run by hand.

```mermaid
flowchart TD
 A[Author] --> AR[Story architect]
 AR --> B[Scene brief]
 B --> N[Novelist]
 N --> R[Blind reader]
 R --> N
 N --> M[Accepted chapter]
 M --> U[Chapter update]
 U --> S[Story state: canon, threads, voice sheets, tics]
 S --> AR
 S --> B
```

Seven core capabilities: architect, novelist, reader, editor, continuity (which runs the chapter update), learn/ingest and colab. They are lightweight capabilities one model can perform, not seven agent systems, and none is a mandatory stage. Everything else in the [catalog](skills/README.md) is deferred.

## Data model
Story state is plain text in the project (and in the series home for shared data); the database is an index.

- Project: id, author intent, genre, intended experience, explicit constraints, current stage.
- Canon: entities, event timeline, relationships, facts, character knowledge and provenance; versioned with effective chapter/scene and status (proposed, accepted, superseded). World truth, character belief and reader knowledge are separate.
- [Threads, promises and arc positions](PLOT-THREADS.md): what is in motion, what the reader has been promised, where each character is in their arc, per book and across the series.
- [Voice sheets](VOICE-SHEETS.md): per-character anchor lines and habits.
- [Scene briefs](SCENE-BRIEF.md): the novelist's input for each scene.
- Tics ledger: per-book tally of recurring devices in accepted chapters. See [continuity](skills/continuity.md).
- Creative profile: the author's own prose first, then other samples, each with its provenance (see [learn](skills/learn.md)); narrator voice; contextual preferences; evidence from selections.
- Developmental memory: hypotheses, discarded options, author feedback, open questions. Not injected by default.
- Manuscript: versioned chapters and scenes, revision history.
- Feedback: specific span, observed effect, inferred issue, severity, confidence, optional alternative, source, disposition.
- Evaluation: blind sample ids, conditions, reader observations, author keep rate, cost.

## Context assembly
| Role | Sees | Does not see |
|---|---|---|
| Novelist | Scene brief, voice sheets for the speakers, a few relevant samples led by the author's own prose, the preceding pages | Thread ledger, tics ledger, analytical rules, abandoned alternatives |
| Blind reader | Only what a reader has read so far | Outline, intent, future chapters, other reviews |
| Continuity | Canon, threads and promises for what the chapter touches, the chapter | Nothing withheld |
| Architect | Accepted vision, canon, thread ledger, arc snapshots | Developmental discards unless exploring them |

Mark canon against hypothesis. Limit style samples to the current need. Preserve project privacy and choose model providers explicitly.

## Skill contract
Each skill declares purpose, when to use it, required and forbidden context, inputs, outputs, allowed writes, budget and stop conditions. It may produce prose, alternatives, observations or a proposed state update; creative output is not forced into an analytical schema. Any skill can be called directly without launching a workflow. Metadata stays out of final prose.

## Authority and gates
Only accepted canon, explicit author constraints and file safety warrant hard validation. Contradictions can be intentional (unreliable narrators, lies, misdirection), so flag them with evidence. Thread, voice and tics reports are advisory. The accepted manuscript is the ultimate authority: facts it states directly are recorded without approval. The author reviews inferences, conflicts, changes to shared series canon and changes of thread status, and approves consequential changes of direction, unless delegated. Unplanned material in a draft is a discovery, not a deviation. Protect accepted passages without freezing the manuscript.

## Chapter flow
Architect names the chapter's threads and writes scene briefs -> novelist drafts uninterrupted -> optional blind read and targeted refinement -> author accepts -> chapter update records what the text states, and proposes inferences, thread movements, voice anchors, tics tallies and discoveries -> author reviews what needs review. The update is the only step that is not optional, because everything downstream depends on state being current. What reaches the author should fit on one screen.

## Implementation phases
Phase 0: prompt cards and the experiments in [research](RESEARCH.md), by hand. Phase 1: story-state files and the chapter update, still by hand or with a small script. Phase 2: reproducible CLI runner with context assembly and local index. Phase 3: optional routing, more skills and host integrations, each only once an experiment supports it. Do not expose account secrets; do not assume chat-account memory is available through an API or CLI.

## Cross-project scope
A book may stand alone or belong to a series or collection, linked by ID with no required directory layout. Shared story state lives as files in a series home; context assembly filters by membership, sharing domain, story time and reader knowledge. See [series and collections](SERIES-AND-COLLECTIONS.md) and [local-first storage](LOCAL-FIRST.md).
