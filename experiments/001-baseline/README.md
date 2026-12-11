# Experiment 001 (with 002 and 007): baseline on a real chapter

Question: does the v1 process, or the author's own prose as a sample, produce a better scene than the bare model given the same brief?

Source: chapter 1 of one of the author's books (Erock and the Sil'varma). The author's chapter is the human control. It is not stored in this repository; keep it, the generated outputs and the answer key local. `.gitignore` here excludes them.

## Cases
- [Case 1](cards/case-1-situational.md): the full scene from a situational brief. Run this first.
- [Case 2](cards/case-2-minimal.md): the same scene from a minimal brief. For the brief-level test (016).
- [Case 3](cards/case-3-aftermath.md): the aftermath only. A short check on restraint.

## Conditions
Same model and settings for all three. Fresh chat each time, memory and custom instructions off.

| | Prompt |
|---|---|
| A | The card alone |
| B | The card through the archived v1 plugin |
| C | The card, then "Passages from the same book, for voice:" and two or three passages of the author's own prose from other chapters. Not this chapter. No rules. |

## Steps
1. Generate five scenes per condition for Case 1. Save each as a text file under `outputs/A/`, `outputs/B/`, `outputs/C/`.
2. Put the copy-edited control chapter in `outputs/control/`. It must be copy-edited for spelling, punctuation and paragraphing only, or it will be recognisable at once.
3. Run `python3 shuffle.py`. It writes numbered files to `blind/` and the answer key to `key.csv`. Do not open the key.
4. A day later, read `blind/` in order. In each, highlight every line you would keep unchanged, then rank all sixteen. A second reader ranking them is worth having.
5. Fill in [the scoring sheet](scoring-sheet.md), then open the key.

## Reading the result
- B no better than A: the v1 process adds nothing.
- C better than A: the author's own prose as anchor is worth building on.
- Where the control ranks shows how far there is to go.

Five samples per condition is a pilot. Trust only large gaps.
