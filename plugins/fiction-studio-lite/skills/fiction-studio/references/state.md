# File-backed project state and recurring operations
Use plain Markdown and small JSON files. Prefer one scheduled coordinator and one canonical writer. Do not invent database-level guarantees.

## Minimum project layout
For initialization and imports follow [project intake](intake.md). Only AGENTS.md and state.json are mandatory on blank initialization; every other file below is created when useful and authorized. Use existing paths where mapped; never overwrite original content. For a whole-book outline or multi-chapter file, keep actual source inventory and provisional virtual units in import manifest, not duplicate active paths in state. Import-specific batch coverage lives outside v1 state, and is not an editorial review checkpoint.
- AGENTS.md: project-specific instruction pointer, authority and operating mode; reference this skill at a versioned location.
- story.md: premise, genre, audience, canon, world, character/relationship profiles, plot/arc and knowledge summaries. Split into folders only when needed.
- outline.md: ordered chapter/scene IDs, beat map and intended emotional progression.
- voice.md: layered author/book/narrator/character/scene rules and examples; [drafting](drafting.md) defines scoped pilot gate and immutable writer handoff using v1 work evidence. Voice-only changes do not bump plan/prose versions.
- decisions.md and immutable decision records: exact phase/scope, actual author source, delegation/protection, supersession; follow [authority](authority.md). State v1 decision pointer shape unchanged; prefer specific decision dependencies.
- plans/CH-0001.md; manuscript/CH-0001.md: stable ID, ordering independent of path. Add chapters as needed.
- continuity.md: scene state, timeline, knowledge, objects, promises/payoffs; shard when needed.
- state.json: active artifact registry, work queue, review pointers, blockers.
- reviews/ and revisions/: immutable reports and proposed/applied edits, named by stable IDs and input version.
Optional releases/ for frozen export manifests. Never create empty documents merely for completeness. Preserve existing layout during import; map it instead of renaming it.

## State v1 — normative contract
Store one UTF-8 state.json at project root. The optional developer JSON Schema is at `templates/state/state.schema.json` in the Lite source package; no runtime validator required. Reject unknown schema versions, malformed state, duplicate JSON keys, dangling references and unknown fields. Never silently rewrite invalid state; read-only diagnosis is safe. Migrate only via explicit mapping with preserved original snapshot, reviewed references, authorized scope and verified atomic transaction.

| Field | Required meaning |
|---|---|
| schema, project_id | integer 1; stable BOOK-identifier |
| source | kind git, repository owner/name, branch, root project-relative path or "."; check actual authorized target |
| mode, authority | interactive/hybrid/autonomous/review-only; routine_local_edits boolean, material_changes explicit/delegated, publish false; delegated requires actual delegation fingerprint and scoped authority |
| order | unique active chapter IDs, in display order |
| artifacts | CH-ID → revision, lifecycle active/archived, stage planned/drafting/drafted/editing/stable/released/imported, scenes array, at least one plan/prose source; optional superseded_by chapter IDs |
| reviews | target/discipline/scope/rubric_version → review checkpoint below |
| work | unique W-ID items: operation, target, status, depends_on W IDs, inputs/dependencies maps, decision_ids, evidence array; optional priority/block_reason |
| candidates | C-ID → matching id, target, status, finding_ids, inputs/dependencies, decision_ids, evidence; optional proposal fingerprint/reason |
| decisions | D-ID → matching id, status proposed/approved/rejected/superseded/deferred, scope, evidence fingerprint; actual approval lives in cited record |

All above fields required, even when empty. Stable CH-, SC-, W-, C-, D-, R- IDs use at least four digits; allocate unused increasing IDs by type, never reuse archived ones. Targets resolve to current project, registered chapter or registered scene; archived references are historical only. Source = {path, blob, revision}; revision positive integer, blob exact 40/64 lowercase hex Git object ID from host. Fingerprint = {path, blob}; fingerprint maps use stable token keys (prose, plan, voice, canon, continuity, etc.). Evidence paths relative to project root; reject traversal, absolute path, symlink/submodule and duplicate active path. Do not include state's own blob or future commit hash in same state. In-chat non-Git one-off source can use explicit transient labels but no fabricated durable Git hashes.

### Semantic preflight
1. Parse raw JSON and reject duplicate keys. Validate shape/enums/schema, unique IDs, map key equality, path containment, authority. Match order exactly to active registry. Active scene IDs and paths unique; chapter aggregate revision >= each artifact revision. Archived mapping remains resolvable. Check supersession, dependencies and target/decision references, including cycles; unknown evidence blocks affected execution.
2. Read actual pinned source/dependency blobs and compare exact identities to registered inputs; verify evidence artifacts and provenance. Historic reports reference original pinned commits; current checkpoints use actual active inputs. Verify decisions against actual approved scope, not merely status. Verified work needs inputs and evidence; skipped_not_applicable needs documented authorized exception. Authorized/drafted/applied/verified candidate requires exact inputs, proposal and matching approved decision/delegation. Verified candidate needs verification evidence; version bump never closes finding.
3. Missing source or blob mismatch blocks write until reconciliation. Do not infer data from summaries or placeholders. Full review requires actual expected coverage, not only valid JSON. Apply Git persistence protocol before mutation.

### Identity and revisions
- Import actual ordered source without changing bytes or paths. Allocate stable chapter and scene IDs; preserve original-to-active mapping and mark inferred boundaries provisional. Initial chapter aggregate revision 1; present plan/prose revision 1; omit absent artifact. Archive retains historical identity and source; record successors and exact source commit in structural mapping. Rename/reorder retains IDs; moving scene transfers ownership, not identity. Merge/split is material, staged and requires approval and reconciled scene/outline/continuity references before cutover.
- Compare old/new actual blobs independently for plan/prose. Each changed artifact increments once per committed content change (including revert). Add new plan/prose at revision 1. Chapter aggregate increments once per transaction if any plan/prose content changes or added/removed artifact; preserve removal history. No content increment for path-only rename, order/archive-only metadata, review-only or no-op when actual bytes unchanged. Recheck affected path/order dependencies even if content unchanged. Example plan/prose/aggregate at 1/1/1 → plan-only 2/1/2; prose-only 1/2/2; both 2/2/2; no-op 1/1/1; revert after prose-only 1/3/3. Never compare numbers alone.
- On external edit, inspect actual Git history and reconstruct evidenced changes with authority; block if uncertain. Do not fabricate missed revisions. Metadata changes never mask external prose change.

## Queue and dependency rules
Use [author authority](authority.md) for decisions, exact phase and scoped invalidation; [status](status.md) for read-only status/inbox. Concept does not authorize implementation. Decision-only changes never bump content revisions. Status never writes.
Use [work readiness and dependency protocol](readiness.md) for every persistent next-operation selection and preflight. It defines exact work/predecessor evidence, cycle/dangling-edge isolation, required review and decision checks, material-candidate and sequential-drafting gates, priority/order tie-breaks, state transitions and outputs. State v1 status and candidate enums are unchanged.

Work status: proposed, ready, in_progress, blocked, awaiting_author, verified, skipped_not_applicable, rejected, failed, stale. Candidate status: open, proposed, authorized, drafted, applied_pending_verification, verified, rejected, deferred, superseded, stale, partial. Model-managed readiness is not a deterministic engine or lock. A malformed dependency graph blocks canonical mutation until authorized repair; independent read-only evaluation may continue without persistence. A valid graph with blocked items does not prevent unrelated authorized ready work. Checkpoint and evidence rules below still apply. 

For candidate aggregation, exact scoped revision, separate regression verification, structural staging, final polish and frozen export follow the normative [revision lifecycle](revisions.md). Preserve v1 statuses, immutable findings, author phases and separate release approval.

## Transactions
Follow [permission-aware Git persistence](git-persistence.md) before every persistent mutation. Single canonical writer; distinct immutable reports for read-only lenses. No unsafe sequential canonical edits, force overwrite or claim without readback.

## Review checkpoints and invalidation
Key = target/discipline/scope/rubric_version, unique per bounded scope. Fields: target, discipline, scope, rubric_version, status (current/stale/partial/historical/not_applicable), report {id,path,blob}, inputs/dependencies fingerprint maps, coverage {kind: full/targeted/partial, expected:[stable units], read:[actual units]}, provenance {actor,kind: independent_assignment/sequential_lens/writer_self_check/author/import/development_fixture,recorded_at ISO timestamp,source_commit exact pinned commit}, history (prior immutable report pointers). Optional disposition for explicit authorized exception; optional revalidation below. [Specialist review protocol](specialist-reviews.md) defines detailed reports, batch manifests outside state v1, and cross-unit completion gates without changing source identity or the schema. Preserve report bytes; create unique report IDs. A targeted result may be current only for its own distinct scope token, never chapter or whole-book scope. Derive expected units from actual registered chapters/scenes, not convenient subset; current requires complete expected coverage, actual matching source/dependencies/rubric and verified report. Partial/unknown = no certification; old input = stale/historical; not_applicable = authorized reason with evidence. No claim of independent execution unless actually supported.

For plan/blueprint checkpoints use [architecture](architecture.md#4-blueprint-and-plan-readiness-review-t020): full current coverage is distinct from plan-gate pass. Review-plan predecessor work is verified for readiness only after blocking findings and required decisions are resolved or explicitly accepted within authority; current report can document failure. Keep prose/plan scopes separate. A prose-only change does not invalidate plan-only coverage when actual relevant inputs/dependencies are unchanged; if prose contributed to evidence or is a relevant dependency, recheck or stale. No new v1 fields.

Pin all applicable dependencies at review start (plan, prose, voice, canon, character/knowledge, chronology, neighbor, order). Compare fresh maps after mutation; if unknown relevance conservatively re-review. Prose change stales affected full-prose lenses even if superficially harmless; unrelated metadata does not. Changed rubric stales corresponding key; keep historical report. Scope/version updates never approve or close candidates. Recompute affected work and candidates too.
 
### Evidence-based revalidation
A new immutable report, not overwriting old or incrementing version. Cite prior_report, prior_inputs, prior_dependencies, comparison {path,blob}, reason and checked_units in revalidation object; include prior report in history; record current full inputs/dependencies, actual coverage and provenance. Compare actual old/new source bytes and dependencies; for unchanged prose with compatible whitespace-only plan delta, prove same scene intent, voice, facts, chronology and knowledge and review affected boundaries. Material plan changes require full affected re-review. For changed prose, only explicitly verified composite review can retain unchanged units plus newly read changed units: demonstrate exact old/new anchors and check boundary effects across every required unit. If any missing/uncertain, mark stale and reread full scope. A targeted note without full composite evidence never advances full review.
 
| Actual change | Default impact | Retain only when |
|---|---|---|
| Dialogue/prose | All affected prose lenses, continuity and downstream knowledge | Unchanged plan-only or unrelated scope with matching deps; composite evidence for changed input |
| Plan | Plan, dependent prose/continuity | Proven independent; compatible changed dependency requires actual revalidation |
| Voice/narrator | POV/dialogue/prose, dependent plans and knowledge | Proven unrelated scope |
| Character/relationship | Character, emotion, dialogue, continuity and dependent plans | Unrelated character scope evidenced |
| Canon/world/plot | Developmental, continuity, affected plans/prose | Unrelated scope proven |
| Chronology/order/scene move | Adjacent and downstream continuity, reveal, structural and book audit | Content-only after path/order coverage checks |
| Typography | Changed prose input stale; copy/proof affected | Narrow actual revalidation of other unaffected lenses |
| Metadata/review-only | No content bump/staleness solely from bookkeeping | Exact unchanged inputs/deps/rubric |

## Bounded coordination and native task handoff
Follow [bounded coordinator, scheduling and convergence](coordination.md) for T036–T038. It supplies the concrete single-run steps, partial resume, prompt and capability gates, finite cycle budget, no-change stop and separate read-only lens protocol. Use existing work.evidence and optional immutable iteration records outside state v1; no new fields or statuses. One writer, no advisory lock guarantee. Native runner test is separately authorized and not implied by direct-read Git capability.
