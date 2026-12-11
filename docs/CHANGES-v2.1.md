# What changed in v2.1

v2.1 applies a design review of v2. The philosophy is unchanged: examples over negative rules, analytical controls kept out of the novelist's context, blind reading, targeted revision. The changes move detail toward the parts that decide writing quality and away from the parts that do not yet matter.

## Added
- [Plot threads, promises and arcs](PLOT-THREADS.md). v2 tracked what is true (canon) but not what is in motion. Threads with a status, a setup and payoff ledger, per-character arc positions per book, dormancy reports and a thread-by-chapter grid.
- Chapter update step in [continuity](skills/continuity.md). After a chapter is accepted, propose a canon diff (facts, who learned what, thread movement, promises) for the author to approve. Without it canon goes stale.
- Thread queries. Continuity retrieves by thread and entity, not by adjacent chapters, so a promise made in book 1 is found in book 3.
- Tics ledger in [continuity](skills/continuity.md). Per-book tally of devices that repeat across chapters. Goes to reviewers and the author, never to the novelist as prohibitions.
- [Voice sheets](VOICE-SHEETS.md). Built from 10–20 accepted lines per character, with habits, avoidances, shifts by listener and changes across books.
- Attribution diagnostic. The tag-stripped "who said this" test, run on a sample of chapters to watch the trend.
- [Scene brief](SCENE-BRIEF.md). Defines what the novelist is handed: particulars, wants and what goes unsaid, not emotion labels.
- Coaching design in [assistive work](skills/assist-and-autonomous.md): reader reaction first, one or two priorities, fixes shown in the author's voice, and voice drift named as the main risk.
- Experiments 013–017 and the author keep rate metric in [research](RESEARCH.md).

## Changed
- Samples. The author's accepted prose is the primary anchor. The short demonstrations in these docs share one deadpan, button-ending register and are flagged as illustrations, not house style. Sample sets must include long, mid-scene passages that end without a turn. See [learn](skills/learn.md) and [novelist](skills/novelist.md).
- Series canon is plain files in a series home, with SQLite as a rebuildable index. v2 made the database authoritative for series data and files authoritative for books; two authority models would drift. The no-required-folder-layout decision is kept: the series home is registered by ID and can live anywhere. This revises a direction marked author-approved in v2, so confirm or revert it. See [series](SERIES-AND-COLLECTIONS.md).
- Model routing. The model-by-brand table moved from the multi-agent design to [research](RESEARCH.md) as untested hypotheses.
- Status hedges and rights caveats are each stated once ([README](../README.md), [local-first](LOCAL-FIRST.md#rights-and-privacy)) instead of in every document.
- Build order. Experiments 001, 002 and 007 by hand on a real chapter come before any further design.

## Deferred
- Hosted service, accounts, subscription and cloud sync: [parked](deferred/HOSTED-AND-SYNC.md) with the full v2 text. `PRODUCT-AND-SYNC.md` is replaced by the shorter [LOCAL-FIRST.md](LOCAL-FIRST.md).
- Building debate and character-actor conversation, until they beat a single writer at equal cost. Trying them by hand is not deferred (experiments 004, 005).
- Six skill notes moved to `skills/later/`: scene imagination, character dialogue simulation, creative partner, orchestrator, taste library, reference curator. Each says what would bring it back.

## Second round
After two rounds of comment from a second reviewer, these were agreed and folded in.

- Canon diffs are tiered. Facts the accepted text states directly are recorded automatically; inferences, conflicts, shared-canon changes and thread status changes go to the author.
- The attribution test is a sampled diagnostic, not a per-chapter check, because optimising for it produces caricature.
- The ledger stays light: two entities, threads and promises, with optional tags. Threads gain reader-knowledge and author-knowledge fields and an exploratory status with no destination.
- Discovery. Unplanned material is noted by the chapter update without having to justify itself; the architect may develop it. Planned, discovered, developed. Experiment 018.
- Sample provenance and recursive drift. Accepted AI prose is not authorship; retrieval caps its share so the system does not train on itself. Experiment 019.
- Sample variety within each category, including passages where little happens.
- Voice sheets hold exchanges and behaviour, not only isolated lines, and include plain exchanges.
- Reader attachment as its own evaluation dimension, with questions for the reader and a caution that simulated readers are weak here. Experiment 020.
- Three brief levels (minimal, situational, detailed) tested in experiment 016.
- Editor returns to the core set, covering critique, coaching and targeted revision. Seven lightweight capabilities, including colab.
- Kinds of help distinguished: review, critique, coach, revise, rewrite.
- Series home defaults to centrally managed storage beside the database.
- Research is sequenced in eight stages, with a bare-model condition in every experiment and a slow long-form run started early.
- Two principles added to the vision: the AI learns the author's voice more than the reverse, and room is left for discovery and not knowing yet.

## Removed
Nothing is deleted. Every v2 document survives here in edited, moved or parked form, and the v2 branch is unchanged.
