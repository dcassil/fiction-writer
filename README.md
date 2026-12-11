# Fiction Studio v2.1 — design workspace

Status, stated once for the whole workspace: this is exploratory design, not an installable release. Everything here is a proposal until an experiment supports it, and model preferences are observations rather than benchmarks. Individual documents do not repeat this.

v2.1 revises the v2 design after review; [what changed and why](docs/CHANGES-v2.1.md). The v2 branch is untouched, main is unchanged, and the previous implementation is preserved under [archive/](archive/).

## Do this first
Run experiments 001, 002 and 007 by hand on one real chapter before building anything. The kit is in [experiments/001-baseline](experiments/001-baseline/README.md); background in [research](docs/RESEARCH.md#first-step).

## Start here
- [Vision](docs/VISION.md): goals, principles and success criteria.
- [Design](docs/DESIGN.md): components, data model, context and authority.
- [Research](docs/RESEARCH.md): experiments, metrics and build sequence.

## Story state
The artifacts that keep a long work coherent. All are plain text files the author can read and edit.
- [Plot threads, promises and arcs](docs/PLOT-THREADS.md): what is in motion and what the reader has been promised, across books.
- [Voice sheets](docs/VOICE-SHEETS.md): each character's voice, shown in accepted lines and exchanges.
- [Scene brief](docs/SCENE-BRIEF.md): what the novelist is handed.
- [Series and collections](docs/SERIES-AND-COLLECTIONS.md): shared canon and arcs without a required folder layout.

## Skills
[Catalog](docs/skills/README.md). Seven lightweight capabilities to start: architect, novelist, reader, editor, continuity, learn/ingest and colab. One model can perform all of them. The rest wait in `docs/skills/later/` until an experiment earns them a place.

## Storage and collaboration
- [Local-first storage](docs/LOCAL-FIRST.md): project files, local index, rights and privacy.
- [Multi-agent interaction](docs/MULTI-AGENT.md): the patterns in use and the ones deferred.
- [Parked: hosted service and sync](docs/deferred/HOSTED-AND-SYNC.md).

Avoid turning this documentation into a giant mandatory writing prompt. Only the relevant portion belongs in a given agent's context.
