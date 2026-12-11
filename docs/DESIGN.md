# Proposed high-level architecture

Status: research design, not a frozen specification.

## Components
A lightweight skill/plugin interface exposes creative operations to a host (ChatGPT, Claude Code, Codex, or standalone CLI). A model-agnostic runtime, if experiments justify it, handles orchestration, model adapters, role context, collaboration budgets and versioned project storage. Start with a simple harness before building infrastructure.

```mermaid
flowchart TD
 A[Author and project identity] --> O[Adaptive orchestrator]
 O --> C[Creative studio]
 O --> E[Editorial studio]
 C <--> E
 C --> L[Lead novelist / architect]
 E --> L
 L --> M[Versioned manuscript and project memory]
 M --> O
```

Creative studio: explorer, scene imagination, character engine, novelist and creative partners. Editorial studio: architecture critique, continuity, blind reader and prose editor. Taste/reference retrieval supports both. These are callable capabilities, not permanent autonomous agents or mandatory stages.

## Proposed data model
- Project: id, author intent, genre, intended experience, explicit constraints, current development stage.
- Canon: entities, event timeline, relationships, facts, character knowledge and provenance; versioned with effective chapter/scene and status (proposed/accepted/superseded).
- Creative profile: authorial sensibility, accepted samples, narrator voice, character voices, contextual preferences, negative examples only when useful, evidence from selections.
- Developmental memory: hypotheses, discarded options, experiments, author feedback and open questions; not injected by default.
- Manuscript: versioned chapters/scenes, accepted fragments, revision history, dependencies.
- Task: goal, deliverable, role, context snapshot, budget, authorized scope, lead, candidate and outcome.
- Feedback: specific span, observed effect, inferred issue, severity, confidence, optional alternative, source and disposition.
- Evaluation: blind sample ids, conditions, human and simulated reader observations, costs, latency, acceptance.

## Context assembly
Retrieve accepted canon and relevant excerpts, current chapter intent, adjacent chapter material, character state and a small number of pertinent examples. Mark what is canon versus hypothesis. Limit stylistic examples to the current need; avoid repetitive imitation. Exclude abandoned alternatives unless specifically exploring them. Give blind readers only material available to a reader at that point. Give character actors only their knowledge and private motivations, not future twists. Editors may see larger context and strict factual constraints. Preserve project privacy and choose model providers explicitly.

## Skill contract (illustrative)
Each skill declares purpose, activation conditions, required and forbidden context, inputs, outputs, optional sample pack, preferred model/harness and effort, allowed writes, escalation, budget and stop conditions. It may produce prose, alternatives, observations, or a structured state update; creative outputs are not forced into analytical schemas. A single task may call a skill directly without launching a workflow. Metadata belongs outside final prose.

## Authority and gates
Only accepted canon, explicit author constraints and operational integrity warrant hard validation by default. Contradictions can be intentional (unreliable narrators, lies, deliberate misdirection); flag with evidence. Subjective editorial advice is advisory. Keep execution constraints and file safety outside the writing prompt. Lead integrates changes; author approves consequential changes to established direction, unless previously delegated. Protect accepted passages without freezing the whole manuscript.

## Adaptive chapter flow
Establish intention -> optionally imagine material or simulate interaction -> compose -> optionally consult creative partner -> optionally blind-read and review -> targeted refinement -> accept and record outcomes. Not eight compulsory gates. Architectural work, scene drafting and final manuscript evaluation use distinct workflows.

## Implementation possibilities
Phase 0: lightweight prompt packs and manually orchestrated trials. Phase 1: reproducible CLI runner with adapters and context snapshots. Phase 2: selective agent collaboration and durable book state. Phase 3: optional automatic routing, preference learning and host integrations. A hosted runtime, API vs subscription CLI usage, persistence and schema choices remain open. Do not expose subscription/account secrets; supported authentication and billing differ across hosts. No assumption that ChatGPT account memory is available through an API or CLI.

See [multi-agent design](MULTI-AGENT.md), [research](RESEARCH.md), and [skills](skills/README.md).

## Cross-project scope
The local shared database distinguishes author-global data from series/collection-owned data. A book may be a standalone project or belong to logically linked groups without a directory hierarchy. Context assembly must filter by membership, sharing domains, revision and story-time/reader knowledge. Project text remains authoritative for project-only data; accepted group canon requires explicit reconciliation. See [series and collections](SERIES-AND-COLLECTIONS.md).
