# Series and collections — shared knowledge without a prescribed folder layout

Status: author-approved scope direction, December 11, 2026. Detailed entity design and operations are proposals.

## Vision
A writer may have standalone books, sequential series, collections of related stories, and books set in the same universe. Knowledge can be shared beyond a single project without becoming part of the author's universal personal taste. Keep this organization logical in the machine-local shared database, not dependent on parent directories. A series folder with fw/ and child book folders remains a valid optional layout, never required.

## Scope model
- System/universal: distributable reference packs.
- User/global: author-wide preferences, learning and portable references.
- Group (series or collection): shared canon, characters, worlds, style, themes, multi-book arcs, timeline and relevant samples, as explicitly selected.
- Project: manuscript, book-specific canon/outline, narrative choices, project samples.
- Inbox/session: pending proposals, not accepted or automatically shared.

A series typically has ordered books and shared narrative continuity. A collection may be ordered or unordered and may share only tone, theme or a style convention, rather than a world. Support the same group abstraction with a type and explicitly enabled sharing domains; do not assume every collection has common canon. Standalone projects require no group. Initially allow one primary series (optional) and zero or more collections; multiple overlapping canon groups or universe hierarchies are future decisions, not necessary for MVP.

## Logical model
- Group: stable UUID, type, title, description, status, revision, enabled sharing domains.
- Membership: group ID, project UUID, optional sequence/order (not a filesystem path), role, sharing policy and status.
- Shared entity: stable ID, scope owner (group ID), kind, revision, provenance and approval status; for canon, story-time validity and reader reveal/knowledge boundaries.
- Project manifest: stable project UUID, group IDs, last observed shared revisions and optional series metadata snapshot/version reference. Local paths are registered locators, not identity. Missing/moved paths can be relinked without losing shared data. Use relative paths within the project.
- Sample/preference: explicit scope owner, provenance, permissions, approved revision, tags and retrieval eligibility.

Keep group records in the shared SQLite database, with optional Markdown/JSON export/import for portability, human inspection and backups. Book-specific source of truth stays in project text files. A group-specific shared text library may live in managed local storage if useful; DB manages its ownership and revisions. Avoid copying the entire series bible into every project or placing an entire manuscript in the database. Optional read-only cached snapshots can support portability; clearly label their revision and freshness. Project-only data is never automatically uploaded or made global. Group membership does not grant access to unrelated projects or external users.

## Context and conflict rules
For creative preference defaults, apply current explicit request > project > enabled group > user-global > universal. When multiple collections supply incompatible preferences, honor explicit per-project priority or ask only if consequential. Do not merge contradictory style rules into a giant prompt. Group-wide canon is different from a preference: a project cannot silently override shared accepted facts. A contradiction may be deliberate, a retcon, alternate timeline, character belief, or error; surface it for lead/author resolution. Store proposed changes separately until approved. Distinguish event chronology from publication/reading order, what each character knows from world truth, and what readers know at the current book/chapter from future spoilers. Retrieve only relevant group material for drafting and never expose future knowledge to blind reader or character actors.

## User experience
During init, offer standalone, join existing series/collection, or create one; skip when not useful. A user may link an existing project later without moving files. Illustrative CLI: fiction-studio series create, series list, series add, series remove, collection create/add, project status; exact command grammar remains open. Removing membership stops inherited context without deleting the book or shared library. Distinguish archive, unlink and delete. A copied project with same UUID needs explicit choice to reconnect, fork as new project, or restore; do not silently duplicate identity.

Learn and ingest ask whether approved findings belong to project, series/collection or global scope. Default project. A recurring character, shared setting, series narrator style or multi-book plot belongs to series when approved; portable general craft may warrant global promotion. If multiple groups exist, explicitly identify destination. AI may suggest promotion after requested work finishes, but author approves shared changes. Moving scope must preserve provenance/rights and avoid unintended broader exposure. Ingest of book two should compare findings with accepted series canon, not overwrite it. Ingest a series from multiple chosen projects only with user-selected scope. Review across books can identify inconsistencies, pacing and arc gaps without loading everything into the novelist context.

## Example
Book 1 lives in ~/writing/book-one, Book 2 in another repository, and Book 3 on a separate drive. Each has its own fw/project.json with a project UUID and association to Series A. The DB contains Series A's shared characters, timeline, arc and voice examples. Book 2 sees approved additions from Book 1 on its next local refresh, filtered to relevant knowledge and story-time. An unrelated standalone novel sees only global preferences and universal references. A collection of short stories can share a narrative sensibility without sharing fictional facts.

## Future hosted path
Represent scope owners and memberships independently of paths and database implementation. Future account sync can include explicitly opted-in group metadata/preferences, not manuscript/canon/sample text automatically. Series canon and sample tags may themselves be sensitive. Support scope-aware export/import, versioned revisions and conflict detection; a project moved to a machine lacking its group data is linked but unavailable/stale until restored, never silently treated as standalone. Multi-user collaboration/authorization, encrypted cross-device content sync and nested groups remain open.

## Tests
Separate project paths and repositories; join/unlink/relink/fork; standalone isolation; group-specific sample retrieval; collection without shared world; cross-book continuity and spoiler boundaries; multiple collection precedence; scoped promotion and deletion; backup/restore and missing-group behavior; ensure project-file edits and local database transactions do not create divergent authoritative copies. Test that a book's distinctive voice may differ from series defaults without accidentally changing shared canon.
