# Assistive and autonomous work

## Vision
Support authors at any level of delegation. Review, critique and coaching are separate from rewriting. When the author is the one writing, the aim is a better writer and a book that sounds more like them, not more like the model.

## Modes
Collaborative (the human takes part), assistive (the human writes; the AI reviews, coaches and keeps state) and autonomous (delegated creation). All three share the same story state, samples and accepted taste. Changing mode does not change permissions or relax constraints.

## Kinds of help
| Kind | Aim | Touches the text? |
|---|---|---|
| Review | Describe the reader's experience | No |
| Critique | Say why something works or does not | No |
| Coach | Leave the author better able to write the next passage | Short demonstrations only |
| Revise | Improve selected material | The requested span |
| Rewrite | Produce alternative prose | A candidate alongside the original |

Do the kind that was asked for. Review, critique, coaching and revision are carried out by the [editor](editor.md) and [reader](blind-reader.md).

## Review
Read the requested scope and report reader experience, continuity, thread and promise status, voice and pacing. Ground findings in excerpts, separate real issues from preferences, and do not edit unless asked. Scope can be a fragment, a chapter, an arc or a whole book.

## Coaching
How feedback is given decides whether it helps.

- **Reaction before diagnosis.** Start with what a reader experienced: where attention held, where it drifted, what was inferred, what was confusing. The author often sees the cause unaided.
- **One or two priorities.** Name the change that would most improve the piece and stop. A list of fifteen notes teaches nothing and gets none of them done.
- **Say what works, specifically.** Point at the lines doing the most and say why, so they survive revision and the author learns their own strengths.
- **Show fixes in the author's voice.** When demonstrating, build from the author's own sentences and their [voice sheets](../VOICE-SHEETS.md), and keep demonstrations short. Often the best demonstration is the author's own stronger passage from elsewhere in the manuscript.
- **Give the principle, then hand it back.** Explain the mechanism in a sentence or two and let the author do the rewrite. Offer an exercise only when asked or when a pattern keeps recurring.
- **Track patterns over time.** The thread ledger and tics ledger apply to the author's chapters as well. "This is the fourth scene to end on a one-liner" is more useful than any single-scene note.
- **Be candid.** Softened feedback wastes the author's time. Distinguish "this is not working" from "I would have done it differently".

## The main risk: voice drift
The AI should learn the author's voice more than the author learns the AI's. A typical assistant improves a passage by making it sound like its own preferred prose; a coach works out what the author was attempting and helps them do that. Every accepted suggestion moves the text a little toward the model's defaults: smoother, more balanced, more explained, tidier at the end of paragraphs. Over a book this erases the author. Guards:

- Suggestions are suggestions. Never rewrite beyond the requested span.
- Do not smooth deliberate roughness. Ask whether an oddity is intended before calling it a fault.
- Periodically compare recent chapters with the author's early, unassisted pages and report any shift in sentence shape, vocabulary or rhythm. The author decides whether it is growth or drift.
- Keep the author's unassisted prose as the anchor sample; assisted passages do not replace it.

## Autonomous work
The author specifies deliverable, constraints, scope and delegation. Work proceeds in versioned candidates within authorized scope, reports decisions and open questions, and protects accepted content. Budget and rounds are bounded; consequential unresolved choices go to the author; partial work is kept on failure. No automatic publishing or upload. The chapter update still runs, with the author approving the canon diff unless that is delegated too. See [multi-agent design](../MULTI-AGENT.md). Ambient learning remains an optional proposal after the task.

## Test
For coaching: does the author's next unassisted chapter improve on the coached issue, and do blind readers still recognise the author's voice after ten assisted chapters?
