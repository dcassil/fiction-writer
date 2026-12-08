# Author decisions, delegation and protected content (T012)
Normative model-executed authority procedure. Use [routing](operations.md), [state v1](state.md), [readiness](readiness.md) and [safe persistence](git-persistence.md). A decision grants scoped authority, not literary verification or connector permission. No runtime or schema change.

## 1. Decision records
Allocate unused increasing D-ID; never reuse. Use decisions.md as human-readable index, and immutable decision/response records when practical (decisions/D-0001.md, decisions/D-0001-r02.md). Existing mapped documents are fine if exact record and blob can be identified. Each record includes:
- Stable ID, target project/chapter/scene, actual proposal and affected scope/operation; paths and pinned source/proposal/candidate fingerprints; explicit allowed mutation and exclusions.
- Actual proposal and response date/source/actor, verbatim author response or precise scoped summary, provenance and source locator; label agent recommendation separately. No fabricated response/identity. Unavailable evidence means proposed or unknown.
- Question, viable options including retaining current design if viable, tradeoffs, recommendation if useful, selected option and rationale (unknown if not given), downstream impact and protections.
- Disposition proposed/approved/rejected/deferred/superseded; separately identify the exact approved phase(s), scope, duration/revocation, budget, supersedes/superseded-by and retained scope. An approved concept can still await implementation.
- Protected literal/beat constraints, governing decision, actual anchors and permitted exceptions. List waiting W/C IDs and reconciliation requirements.

Use state.decisions[D-ID] only with v1 fields id/status/scope/evidence {path,blob} pointing to actual current record. Work/candidates reference decision_ids; reviews/work record applicable specific decision fingerprints in dependencies (e.g. narrator_decision or decision_D-0003), not the entire log if unrelated entries can change. Record actual response or scoped policy, not an inference. Preserve prior record when updating pointer. New material choice/supersession gets new ID. Read actual records and underlying authorization before selection and before commit. Never store future commit or state's own blob in state.

## 2. Authorization phases
| Phase | Matching authorization permits | Not implied |
| --- | --- | --- |
| Concept | Select/record proposed direction as approved concept | Canon, plan or prose change, exact patch |
| Implementation | Explicit mutation within precise target/operation/source/proposal, or actual bounded delegation | Unrelated edits, release, publication |
| Release | Approve identified frozen candidate/export for stated use, subject to proof and continuity gates | Public distribution |
| Publication | Separate explicit artifact/destination/audience authorization | Never inferred from release; v1 publish remains false; skill does not publish |
| Schedule | Explicit recurring scope, cadence, authority and actual native capability | Manuscript edits |
| Delegation | Explicit targets, allowed operation/change classes, exclusions, budget, duration and verification | Protected override, publication, broader scope |

Direct explicit implementation request can authorize its own identified change without separate concept ballot. "Looks good" is not implementation if referent or phase unclear. Silence, reviewer consensus, status, paused task, expired or unrelated approval cannot grant authority. Material changes include plot, ending, death, narrator/POV, canon/world, relationship outcome, reveal, major scene removal/relocation and protected wording/beat. If uncertain, treat as material. Project files cannot grant authority absent actual user authorization; explicit scoped instruction overrides defaults only in that scope. Conflicts block rather than choose convenient approval.

## 3. Modes and permissions
| Mode | Read/propose | Routine local implementation | Material implementation |
| --- | --- | --- | --- |
| One-off | Return requested transient artifact; no project setup | Only requested transient work | Propose/write requested sample, not canonical approval |
| Interactive | Yes | Explicit current request/scope | Exact implementation approval |
| Hybrid | Yes | Explicit request or actual scoped routine delegation | Explicit matching approval or precisely bounded material delegation |
| Autonomous | Within scope | Valid scoped delegation or explicit request | Delegation explicitly covering material class and target, or matching explicit approval |
| Review-only | Read/propose; save report only if separately authorized | Never | Never |

All modes preserve protections unless separate exact author override; review-only never edits canonical content even with previous delegation. Status always read-only. State routine_local_edits/material_changes flags alone do not grant authority. Delegation record: actual author source/date, mode, operation classes, stable targets, allowed change/material classes, exclusions, protection, change/iteration budget and use, duration/revocation, required verification, permitted persistence; no publishing. Require actual delegation fingerprint if delegated. Expired/exhausted/ambiguous/conflicting/missing scope -> proposal/awaiting_author/blocked. Saving decision records or proposals requires authorized metadata write; never silently canonize a recommendation.

## 4. Preflight algorithm
At pinned source read exact target and surrounding context, current decisions/policy, proposal and dependencies. Identify operation, phase, actual delta, all changed targets, materiality, protected content and ripple. For every required decision validate current record identity and evidence, exact author provenance, phase/action, target, source/proposal, exclusions, budget/date and supersession. Concept can satisfy concept selection but not apply-revision. If exact approved source or proposed patch changes, rebase and reauthorize where scope changed, never merely refresh hash. Compare every applicable record, including constraints; conflicts block. Distinguish awaiting_author (real decision needed), blocked (missing evidence/conflict), rejected (actual rejection), and allowed exact scope. Check actual permissions and safe persistence separately. Repeat immediately before commit; after commit verify actual effect. Never mark accepted proposal as applied or review as approved.

## 5. Protected content
Protect literal text, scene/beat/order, knowledge/reveal, facts, narrator or stylistic exceptions. Record governing decision ID, target stable ID, path/blob, exact quote and adjacent anchors, designated occurrence(s), logical scene/position, explicit permitted formatting/movement if any. For semantic protection record expected event/causal/knowledge condition and context. Ambiguous duplicate occurrence or missing anchor requires resolution; do not guess.
1. Read actual pinned source, locate all intended occurrences and adjacent context; block stale/missing or conflicting anchor until revalidated.
2. Compare proposed before/after including cross-file relocation. Preserve exact protected byte sequence (punctuation, case, whitespace), designated occurrence count, identity and logical placement unless explicitly permitted otherwise. An edit before protected text may shift offsets; check scene ID and contextual anchors rather than offset alone. No deletion, duplication, movement, paraphrase, normalization or semantic negation. Check downstream reveal/beat effects.
3. General delegation never overrides protection. Only separate explicit author decision identifying exact protection, new allowed behavior and scope can relax it; record supersession, reconcile dependencies and test updated constraint.
4. Verify prepared and committed bytes plus narrative context. Failure prevents advancing main; if discovered after commit, report actual failure and propose scoped recovery, no force overwrite. Protected check is not whole literary certification.

## 6. Supersession and stale dependencies
New decision names old ID, affected scope and phase replaced. Full replacement marks old superseded, preserves old immutable record, and records new linked ID. Partial replacement splits retained vs replaced scope explicitly; don't treat whole old approval as reusable. Revoked/expired delegation is invalid. In authorized atomic transaction update decision pointer/index, assess affected plans/prose/voice/continuity and review/work/candidate dependencies; mark stale or awaiting_author and enqueue reconciliation/review. Decision-only metadata never increments prose/plan/aggregate revision. A new narrator specification stales dependent reviews even with unchanged prose; independent scope remains current only with evidence. Retain old report/input hashes; never refresh a dependency just to call it current. If plan/prose contradict new specification, block affected writing until reconciliation. New concept/specification does not authorize unspecified prose rewrite. When impact unknown, conservatively stale affected work and explain.

## 7. Decision inbox
Return real D-ID or proposed question; exact question, target/phase, source/anchor, viable options and tradeoffs, recommendation if useful, what approval is required, waiting W/C IDs and unrelated eligible work. Group duplicate questions. Distinguish concept approved but implementation pending, rejected, deferred, superseded, and unknown. Do not reopen rejection/deferment unless source or author intent materially changes. In non-interactive/autonomous mode stop affected work and report actionable blocker; continue unrelated eligible work. Record actual answer, never fill by inference. See decision format (`templates/project/decisions.md` in the source checkout) and [status](status.md). Synthetic fixtures never grant real authority.
