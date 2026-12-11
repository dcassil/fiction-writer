# /learn — additive learning and taste discovery

## Vision
Learn from existing work, supplied examples and the author's feedback, incrementally, without converting taste into a long negative rule list. The author can run /learn repeatedly.

## Proposed interaction
Inspect fw/samples/ (including inbox) and optionally an existing root samples/ folder, plus discover existing manuscript candidates without reading their contents until scope is chosen. Ask only relevant questions: "Would you like me to learn from your existing work, from samples you've added, or would you like to paste samples?" Allow any combination, selected chapters/files, or skip. Accept pasted text or one/many files. During init offer this when sources exist; no mandatory gate.

Process new or changed sources by stable ID/hash; classify examples, infer tentative preferences, show concise findings and examples when useful. Distinguish author-created prose from references, accepted material from drafts, project voice from general taste, and preference evidence from speculation. Build/update local sample index additively; unchanged items are not reprocessed. Preserve existing explicit decisions; flag conflicts, ask for approval for consequential preference changes, track superseded/deleted items, and support undo. Missing files aren't automatically deleted global records. User can correct tags or reject interpretations.

Learning outputs: source manifest, sample index, tentative observations with evidence, approved preference updates, unresolved questions, scope recommendations. Never rewrite manuscript as part of learning. Respect source rights, privacy, model transmission consent and local-first sync defaults. A sample is a demonstration, not necessarily a style command.

## Ambient learning
Other skills contain a lightweight optional learning hook: when an agent or user recognizes an especially good fragment, finish the requested writing task first, then ask once whether to preserve it. Suggest project scope by default; recommend global only when portable and appropriate. User explicitly chooses; no surprise cloud uploads or promotion. Deduplicate; don't repeatedly interrupt or ask about previously declined fragments. User can invoke save/learn directly.

## Test
Repeated imports, conflicting samples, multiple projects, offline mode, changed/deleted files, rights/scope isolation, promotion and correction. Compare retrieval and author satisfaction over time.

## Series and collection learning
Default project; suggest an explicitly named series/collection when material is reusable across its books but inappropriate for author-global taste (e.g. a recurring character voice). Global remains separate. Author approves promotion; enforce group membership and permissions. No automatic sharing or cloud upload. See [scope design](../SERIES-AND-COLLECTIONS.md).
