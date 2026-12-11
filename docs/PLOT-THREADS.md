# Plot threads, promises and arcs

## Why
Canon answers "what is true". It does not answer "what is in motion" or "what does the reader expect". In a series with several orbiting plots the usual failures are a thread that quietly goes dormant, a promise made early and never paid, a payoff with no setup, and a character whose arc resets between books. Reading adjacent chapters catches none of these, because the setup can be a whole book away.

## Records
Plain text under `fw/threads/` for a book, or in the series home for series-wide threads. One file per thread is fine.

**Thread**
- id and title
- the question it poses to the reader, in one line ("Will Mara find out who sold the ledger?")
- scope: scene sequence, book or series
- type: main plot, subplot, relationship, mystery, character arc, thematic
- status: planned, opened, active, dormant, resolved, abandoned
- characters who carry it
- where it opened and where it last moved
- intended resolution window, which may be "unknown"
- links to other threads: blocks, feeds, mirrors
- movement log: chapter reference and one line on what changed

**Promise** (setup and payoff)
- id, and what the reader was shown or told
- where, and how loudly: planted quietly, flagged or foregrounded
- the thread it belongs to
- status: open, paid, deliberately subverted, dropped
- where it was paid

Promises include objects, questions, threats, vows, foreshadowing and running jokes.

**Arc position**, per character per book: where they start, the want or belief under pressure, the turning points reached, where they are now. One short paragraph, updated when a chapter is accepted. A snapshot is taken at the end of each book and the next book starts from it.

**Knowledge events** (who learned what, and where) already live in canon. Thread movements link to them.

Like canon, every status holds at a point in story time and in reading order.

## Views
- Thread-by-chapter grid for a book. Rows are threads, columns are chapters, cells mark advance, mention or payoff. Braiding and gaps show at a glance.
- Dormancy report. Active threads untouched for more than N chapters. The author sets N per thread; a slow series thread may tolerate a whole book.
- Open promises at any point in the story.
- End-of-book review. Book-scope threads still open, promises paid, promises carried forward on purpose, promises forgotten. Each book should close its own threads while advancing the series ones.
- Series view. Series threads across books, and each character's arc snapshots book by book.

## How it is used
- The architect creates and revises threads while outlining and names the threads each chapter moves.
- The [scene brief](SCENE-BRIEF.md) lists threads in play and any promise to plant or pay.
- Continuity queries by thread, not adjacency. For a chapter touching thread T it retrieves T's movement log and open promises wherever in the series they sit.
- After acceptance, the chapter update proposes thread movements and new promises. See [continuity](skills/continuity.md).
- The novelist sees the brief, not the ledger.

## Authority
The author approves opening, resolving and abandoning book and series threads. A thread may be left open on purpose and a promise may be subverted on purpose; the status records that so it is not flagged again. Reports are advisory.

## Test
Plant a dropped subplot, an unpaid promise from an earlier book, a payoff with no setup and an arc reset. Compare detection by thread query, adjacent-chapter reading and whole-project context. Count false alarms on intentional open endings. This is experiment 013.
