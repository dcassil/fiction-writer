# Local-first storage

Replaces the v2 `PRODUCT-AND-SYNC.md`. The hosted service, accounts and cloud sync are [parked](deferred/HOSTED-AND-SYNC.md).

## Principle
Text files are the source of truth; the database is a rebuildable index. This holds for a book and for a series alike. The author can read, diff, hand-edit and version every piece of story state with ordinary tools, and nothing requires a network, an account or a daemon. Model inference may still need network access.

## Project workspace
```
project/
  [existing manuscript and folders, unchanged]
  fw/
    project.json     stable project UUID, group memberships
    canon/           facts, timeline, character knowledge
    threads/         threads, promises, arc positions
    voices/          voice sheets
    briefs/          scene briefs
    ledger/          chapter updates, tics tallies
    samples/
      inbox/
      project/
    preferences/
    drafts/
    index/           disposable, git-ignored
```
Do not change existing user files without permission. Keep generated caches, private copyrighted text and tokens out of Git by default.

## Series home
Each series or collection has a folder of the same kinds of files for what its books share. By default Fiction Studio manages it centrally, beside the database:
```
.fiction-studio/           per-OS application data directory
  studio.sqlite            index, relationships, learning events
  global/                  author-global preferences
  samples/                 author-global samples
  series/
    <series-id>/
      series.json
      canon/
      threads/
      voices/
      timeline/
      samples/
      style.md
  collections/
```
The author does not have to arrange book projects in any particular way. A series home is registered by group UUID and can instead live in a folder the author picks or in its own repository. Books link to it by ID, so no parent/child layout is required. See [series and collections](SERIES-AND-COLLECTIONS.md).

## Local database
One lightweight database per machine (SQLite recommended) in the per-OS application data directory. It holds:
- the registry of projects and series homes, with their current locations
- memberships and revision metadata
- author-global preferences and the global sample index
- search projections over project and series files

Everything derived from files can be rebuilt from them. File edits are detected on init, session start or explicit refresh and re-indexed incrementally. Identities are stable IDs and content hashes, never absolute paths, so moved folders can be relinked. Use migrations, transactions and SQLite's own backup mechanism. Full-text search and metadata filters first; embeddings only if retrieval quality demands them. Tokens belong in the OS credential store, not in settings.

## Scopes and precedence
Universal packs, author-global, series/collection, project, and an inbox for unapproved material. For preferences: current explicit request > project > series/collection > author-global > universal. Global taste is inspiration, not a mandate. Shared canon is different: a book cannot silently override accepted series facts; conflicts are surfaced for the author.

## Promotion
Project scope by default. Suggest series scope for material reusable across that series (a recurring character's voice, shared canon). Suggest global only for portable craft that does not depend on named characters or plot, matches expressed taste and has rights that permit it. The author approves every promotion and can demote or delete. Suggest at the end of requested work, once, and do not repeat declined suggestions.

## CLI and onboarding
Illustrative commands: `fiction-studio init`, `status`, `doctor`, `refresh`, `series create|add|remove`, `samples import|promote`, `config`. Init is idempotent: detect an existing `fw/` and manuscript, scaffold what is missing, offer ingest if there is existing work and learn if there are samples, and never run heavyweight reading automatically. Re-init preserves accepted state.

## Rights and privacy
Stated here once; other documents link to this section.

- Public-domain sources need the exact work, edition, translation and jurisdiction verified before anything is distributed. Project Gutenberg and Standard Ebooks are candidates, not clearance.
- Private copyrighted excerpts may be supplied to a model when the user chooses and has a basis to do so. Private use is not automatically fair use, and there is no universal safe excerpt length.
- External model inference transmits the selected text, and provider retention varies. Say so before sending private material.
- Private excerpts are never included in distributed packs, shared exports, telemetry or any upload by default.
- Record provenance, rights status and allowed uses with each sample. Offer an original demonstration of the same technique where a source cannot be shared.
- Project content stays in the project unless the author promotes it.

## Open decisions
Folder conventions, supported hosts, whether universal packs are bundled or fetched, and the default location of a series home.
