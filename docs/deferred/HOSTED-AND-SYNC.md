# Hosted service, accounts and sync — parked

Parked in v2.1. This is the v2 product document, kept whole so nothing is lost. The local-first parts are superseded by [LOCAL-FIRST.md](../LOCAL-FIRST.md), which is the current reference. The hosted dashboard, accounts, subscription and cloud sync sections below are not planned work; revisit them only after writing quality is demonstrated and a real cross-device need appears.

## Vision
Serve collaborative, assistive and autonomous writing. A small dashboard, backend/database, user accounts, signup and possible subscription model provide portable preferences and learning. CLI handles init, plugin installation, API interface, local workspace, login and sync. Preserve normal file-based writing and offline operation; cloud is optional for core creative use. The database primarily supports settings, preferences and learning data, not manuscript storage.

## Preferred initial architecture — local database first
All projects on a user's machine share one lightweight database (SQLite recommended, pending implementation decision) in a per-OS user application data directory. Project files remain portable human-readable text. The CLI and host skills use a common application/repository interface rather than implementing storage separately or issuing arbitrary SQL. No daemon or hosted account is required for local operation; model inference may still require network access.

Source of truth: project manuscript, accepted canon, project-specific preferences and project samples are text files within the project (or existing user-selected paths). The global database owns approved cross-project preferences, global sample metadata and text or references to locally managed source files, learning decisions, pack manifests, project registration and revision metadata. Project-specific indexes in the DB are disposable projections, not a second authoritative copy of the book. Keep private source text out of logs and Git by default. Use stable project and sample IDs, hashes and revisions rather than absolute paths as identities.

Shared data flows through the same local application interface: project reads effective global preferences/samples, overlays project-specific files, and proposes approved global additions. Global writes transact in the database; file edits are detected on init/session/explicit sync and re-indexed incrementally. Changes in project A become available to project B on its next access/refresh, without copying entire libraries. Do not perform two-way mirroring of every file or overwrite project decisions with global defaults. Cross-store promotion should be idempotent and recoverable: record a stable source ID/hash and approval, commit global record, then update project reference; reconcile interrupted operations on next run. Never require cloud access for these operations.

Implementation proposal: versioned SQLite migrations, transactions, foreign keys, busy timeout and appropriate concurrency handling (WAL if appropriate); backups using SQLite-supported mechanisms, not naive copying of an active DB. Initial logical entities: global preferences, samples, tags, preference/learning events, pack versions, project registry, optional local search projections. Full-text search and metadata filtering first; embeddings optional only if retrieval quality merits them. Provide local export/import and rebuildable indexes. Separate settings and credentials; tokens in OS credential store.

Future boundary: define domain operations such as list/resolve samples, approve promotion, read/update preferences, register project and fetch changes. Local repository implementation first; future remote adapter and sync transport use the same domain IDs, revision semantics and authorization boundaries. A future backend may use a different database engine and account scope without changing project text layout or writing skills. Do not build networking, auth, dashboard, subscriptions or elaborate distributed synchronization before a proven need. Introduce portable versioned records now, not an always-running server or speculative synchronization framework. Cloud sync, if added, remains opt-in with explicit content allowlists as described below.

## Series and collection scope
The shared local database also owns logical series/collection entities, memberships and approved group-level data (canon, characters, styles, samples, timelines and multi-book arcs). Projects remain independent directories linked by stable IDs. A shared database is not equivalent to global scope: group data must be retrieved only for eligible member projects. Standalone books remain supported. Group preferences sit between project and author-global defaults; shared canon is explicitly reconciled rather than silently overridden. See [series and collections](../SERIES-AND-COLLECTIONS.md) for ownership, portability, onboarding, spoiler isolation and promotion rules. Group content remains local by default.

## Workspace proposal
```
project/
  [existing manuscript and folders, unchanged]
  fw/
    project.json
    canon/
    samples/
      inbox/
      project/
    index/
    preferences/
    drafts/
    sync/
```
A user-global library outside any particular project (e.g. OS application data folder) contains downloaded universal packs, private global examples and global settings. Project index references global items by stable IDs and hashes; no need to replicate all raw samples per project. Optionally accept a pre-existing root samples/ folder as an intake source. Keep generated caches, private copyrighted text, tokens and machine-local sync state out of Git by default; provide explicit sharing/export controls. Do not change existing user files without permission.

## CLI and onboarding
Illustrative commands: fiction-studio init, login, logout, install [host], sync, status, doctor, samples import/promote, config. Use supported provider authentication; store tokens in OS credential storage. Expose local API or MCP interface only as needed by host integrations. Init is idempotent: detect existing fw, existing manuscript, host plugin installation and login state; scaffold missing files; optionally pull global settings and universal packs after user selection; offer install/login but permit offline mode. Offer /ingest if existing work, /learn if samples or existing work, or start a new project via collaboration. Never run heavyweight reading or upload automatically. Show next useful commands. Re-init preserves accepted state.

## Reference layers
1. Universal: versioned curated public-domain (verify exact work/edition and jurisdiction) and original or licensed samples distributed with plugin or downloadable packs.
2. User global: private examples and generalizable preferences reusable across books, explicitly approved; raw text local by default.
3. Series/collection: approved shared references and preferences limited to explicitly linked projects.
4. Project: manuscript-specific accepted prose, character voices and world-specific preferences; stays scoped to that project.
5. Session/inbox: unprocessed imports or proposed fragments; no automatic promotion.

Personal copyrighted excerpts may be supplied privately to the model when the user chooses and has an appropriate basis to do so; private use is not automatically fair use. Do not distribute or include in shared exports, training, telemetry or hosted research by default. Warn that external model inference may transmit the selected text and provider retention varies. Offer original demonstrations of the same general technique or licensed/public-domain alternatives. Record provenance, author/title/edition where known, source rights status, permissions, sensitivity and allowed uses. No automatic uploading raw excerpts or derived representations that leak source text.

## Sync semantics (proposed)
- Local global library is the single shared source for all projects on a device; projects resolve global IDs at runtime. Add/promote in A and B can see it on next index refresh without copying or downloading duplicate text.
- Cloud sync defaults to global settings, explicit preference decisions, approved non-sensitive tags/learning metadata and versioned pack manifests. Raw manuscript and samples stay local. Derived data can also be sensitive; use allowlisted fields, inspectability and opt-out. No project content or private embeddings in sync by default.
- Across devices, metadata-only records may reference unavailable raw text. Mark unavailable, don't invent it or use stale content. User can manually export/import private global samples, or opt into a separately designed private encrypted sync mechanism after reviewing privacy, key recovery, storage and rights considerations. Do not promise that metadata-only sync transports example text.
- On init, explicit sync, and optionally at session start when online, pull approved global updates. Existing projects refresh indexes when shared library revision changes. No uncontrolled rewriting of project voice; pin/override global samples per project, with a notification or diff when useful.
- Track immutable sample ID, content hash, revision, scope, provenance, user approval, timestamp, tombstone, device sync cursor and availability. Deduplicate on hash within appropriate rights/scope; preserve attribution and revisions. Use idempotent upserts and optimistic versions; additive events union, conflicting settings resolve via explicit choice for meaningful conflicts, low-risk preferences may use documented last-write-wins. Deletion propagates via tombstones; distinguish remove from project vs delete globally. Retry offline queue on reconnect, never block writing. Use per-account authorization, backups/deletion/export policies; no claim of encryption until implemented.
- Effective preferences: explicit project overrides > applicable series/collection preferences > approved user-global preferences > universal defaults; specific current author request supersedes defaults. Global taste is inspiration not a strict style mandate.

## Promotion decisions
Project-only by default. AI may recommend series/collection scope for portable material within that group (shared character voice, canon or narrative conventions); author chooses the destination. AI may recommend global when a fragment demonstrates portable craft (comic timing, natural interaction, subtext, rhythm, reveal), is not dependent on named characters/canon/plot context, matches expressed taste, is strong enough to reuse, and rights/privacy permit the intended scope. Project-specific voice, plot spoilers, intimate material, unconfirmed drafts and examples tied to a single book stay local unless author explicitly decides otherwise. Global scope does not mean public distribution or cloud upload. Offer global original derivative example with different expression when appropriate. Author approves promotion and may demote/delete; keep project references by ID, avoid duplicates. Suggest at end of requested work, not mid-flow; suppress repeated suggestions.

## Hosted dashboard
Potential minimal features: signup/login/account, settings and sync controls, approved global preference/learning metadata, universal pack catalog/version, devices/sync status, data export/delete, optional subscription/billing. Consider local-only MVP before backend; evaluate willingness to pay and cross-device need. No mandatory hosting, model proxy, manuscript uploads, or full web editor assumed. CLI and plugin should still be useful when service unavailable. Hosted subscription is a business hypothesis; decide what value justifies it and distinguish model provider costs.

## Open decisions
Folder conventions, supported hosts and local interface, platform-specific auth/storage, licensing verification, dashboard scope, free vs paid capabilities, sync encryption and conflict UI, whether universal packs are bundled or on-demand, and how much derived learning is safe/useful to sync.
