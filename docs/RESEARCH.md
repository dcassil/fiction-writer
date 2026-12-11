# Research, evaluation and build sequence

## First step
Before any further design or infrastructure, run experiments 001, 002 and 007 by hand on one real chapter of the author's own work. Three conditions, five samples each, read blind. The cheapest useful metric is the author's keep rate: of the lines and passages produced, how many would the author keep unchanged. Record it for every condition in every experiment. If examples do not beat rules, or the plugin does not beat the bare model, most of this design changes, so find out first.

## Method
Keep prompts, source material, model version/harness, context, effort and budget recorded. Randomize anonymized output order. Use several seeds/samples per condition and more than one genre. Prefer author and independent human reader preference, with blind agent reactions as supplementary evidence. Assess originality, character differentiation, natural dialogue, narrative rhythm, subtext, humor recognition, emotional credibility, suspense, continuity, willingness to continue and memorable passages. Do not optimize to AI detector scores. Measure cost and latency alongside quality; compare equal-budget and unconstrained baselines.

## Experiments
| ID | Comparison | Question |
|---|---|---|
| 001 | Unconstrained model vs archived plugin | Does the original process add or subtract creative value? |
| 002 | Negative rules vs positive instructions vs original examples | Which produces more natural writing? |
| 003 | Direct prose vs imagination-first | Are independently imagined details useful? |
| 004 | Single writer vs multi-model collaboration vs best-of-N | Does interaction add value beyond more samples? |
| 005 | Solo dialogue vs character-agent turns | Do agents create believable spontaneity and distinct voices? |
| 006 | Informed editor vs blind reader | Which diagnoses actual reader experience? |
| 007 | Abstract style guide vs accepted prose reference | Does retrieval better preserve distinctive voice? |
| 008 | Whole rewrite vs targeted revision | Which preserves strong material while fixing actual issues? |
| 009 | Low/medium/high effort and ChatGPT Chat/Codex/Claude/API harness | Separate model, harness and reasoning effects where possible. |
| 010 | Multi-chapter and novel-length longitudinal comparison | Does quality persist and canon remain coherent? |
| 011 | Rotating lead vs fixed lead vs consensus | Does specialization outperform homogenized collaboration? |
| 012 | Selective context vs complete project dump | What context helps rather than distracts? |
| 013 | Thread-ledger queries vs adjacent-chapter reading vs whole-project context | Which catches dropped threads, unpaid promises and arc resets, with fewest false alarms? |
| 014 | Voice sheet of anchor lines vs adjective description vs none | Does tag-stripped speaker attribution improve, and does it hold into a second book? |
| 015 | Sample set in one register vs mixed registers and lengths | Does a narrow sample set pull every scene toward the same cadence? |
| 016 | Emotion-label brief vs particulars brief ([scene brief](SCENE-BRIEF.md)) | Does brief content change how director-like the prose is? |
| 017 | Tics ledger feedback vs none over ten chapters | Do repeated devices fall without the prose going flat? |

Use the existing toddler Viking test where available; add original humorous, somber, romantic, suspenseful, action and quiet everyday scenes, including ironic dialogue and earned twists. Avoid relying on one story. Start with five independent samples per condition as a manageable pilot, not a statistically definitive sample. Include human-written controls when available and appropriately licensed. For twist tests, record predictions before revealing the answer. For humor, separate recognizing the opportunity from executing it. For revision, compare the original and candidate blind and explicitly assess lost strengths.

## Routing hypotheses (author observations, untested)
Moved here from the multi-agent design. These are impressions from one author's use in late 2026 and will date; none is a routing rule.

| Task | Hunch |
|---|---|
| Book architecture and chapter outline | Claude or ChatGPT both capable; an independent second architect may help |
| Chapter prose and integration | Claude reads more natural given a developed outline |
| Recognising humour, sarcasm and implied meaning | ChatGPT stronger at spotting; Claude strong at executing once spotted |
| Emotional implications | ChatGPT or a blind reader spots; novelist realises |

Test same-model, different-context before different-model: a second model is only worth its cost if it beats a second sample.

## Harness investigation
Compare ChatGPT chat and Codex CLI at matched model/effort where possible, default vs minimal custom instructions (verify current supported configuration), Claude with comparable context, direct API with a minimal prompt. Exact internal prompts, model snapshots and sampling parameters may not be controllable. Do not attribute differences to a single factor without evidence. Record authentication/billing differences; do not assume subscription chat access via API.

## Suggested build milestones
1. Preserve v1 as a baseline; run the first step above with small standalone skill cards and the author's own prose as examples.
2. Manually run independent alternatives and lead/editor collaboration. Test examples vs rules before adding orchestration.
3. Add a reproducible model adapter/harness and trace format only if gains justify it.
4. Prototype the blind reader, chapter update, thread ledger and voice sheets on real chapters; test independently. Character-agent interaction and debate only if 004 and 005 justify them.
5. Add selective project memory and sample retrieval; run long-form regression and human review.
6. Consider packaging/installable host integrations after core writing quality is demonstrated. Hosted service and sync stay [parked](deferred/HOSTED-AND-SYNC.md).

## Decision discipline
Record hypothesis, setup, outputs, blind preferences, observed failures, costs and interpretation. Label author observations separately from controlled results. Keep failed experiments and surprising successes. Do not add new mandatory rules for every failure. Prefer changing context, examples, routing or a narrow capability. A negative outcome is a useful finding.
