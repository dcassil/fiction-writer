# Running the tests

There is no plugin to install. v2 is a set of ideas, so each test tries one idea by hand: you paste a prompt into an ordinary chat, save what comes back, and read the results without knowing which is which.

## What you need
- One chat model, used for everything in a test (Claude or ChatGPT, in the app).
- A computer with Python 3 and this repository cloned.
- A text editor.

## Setup, once
1. In the chat app, turn off memory and custom instructions, or use a temporary chat. Otherwise earlier conversations leak into the results.
2. In a terminal:
   ```
   cd experiments/test-1-baseline
   mkdir -p outputs/A outputs/C outputs/control
   ```
   Everything under `outputs/` stays on your machine; git ignores it.

## Test 1: does your own prose as a sample beat the bare model?
The scene is Erock asleep on watch, from chapter 1.

1. **Condition A.** Open a new chat. Paste [test-1-baseline/card.md](test-1-baseline/card.md). Save the reply as `outputs/A/1.txt`. Repeat in a new chat each time until you have five.
2. **Condition C.** Same, but under the card add the line `Passages from the same book, for voice:` and paste two or three passages you wrote from chapter 2 (not chapter 1). Save as `outputs/C/1.txt` to `5.txt`.
3. **Control.** Save the copy-edited version of your own scene as `outputs/control/1.txt`.
4. **Blind.** From the `experiments` folder run:
   ```
   python3 shuffle.py test-1-baseline
   ```
   This writes numbered files to `test-1-baseline/blind/` and the answers to `key.csv`. Do not open the key.
5. **Read.** Wait a day. Read the blind files in order. Highlight every line you would keep unchanged, then rank all eleven.
6. **Score.** Fill in [the scoring sheet](test-1-baseline/scoring-sheet.md), then open `key.csv`.

What it tells you: if C beats A, anchoring on your prose works. Where your own scene ranks shows how far there is to go.

Optional condition B, the old v1 plugin: only if you still have v1 installed from the main branch. Run the same card through it and save to `outputs/B/`. Skip it otherwise.

## Test 2: does giving the writer the whole plot leak the twist?
The scene is Erock meeting Anna in the library, from chapter 2.

1. `mkdir -p test-2-plan-leak/outputs/with-plan test-2-plan-leak/outputs/no-plan test-2-plan-leak/outputs/control`
2. Five new chats with [card-with-plan.md](test-2-plan-leak/card-with-plan.md), saved to `outputs/with-plan/`.
3. Five new chats with [card-no-plan.md](test-2-plan-leak/card-no-plan.md), saved to `outputs/no-plan/`.
4. Your own copy-edited library scene in `outputs/control/1.txt`.
5. `python3 shuffle.py test-2-plan-leak`
6. Give the blind files to a reader who has read chapters 1 and 2 but does not know the plan. After each one they write down what they think Anna is and where the story is going, then rank them. Use [the scoring sheet](test-2-plan-leak/scoring-sheet.md).

What it tells you: if readers guess the twist from the with-plan scenes, the plan leaked, and the novelist should be given less.

## Rules for both
- New chat for every run. Same model throughout a test.
- Save the reply exactly as given. Do not fix anything.
- Do not open `key.csv` until scoring is done.
- Five runs per condition is a pilot. Trust only large gaps.
- Note the model and date on the scoring sheet.

The [optional cards](test-1-baseline/optional/) for test 1 (a minimal brief, and the aftermath alone) are for later.
