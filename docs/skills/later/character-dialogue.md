# Character engine and dialogue

Deferred in v2.1. The persistent part of this note (identity, voice, knowledge) is now the [voice sheet](../../VOICE-SHEETS.md) plus canon knowledge records, and is core. Building the multi-actor simulation below is deferred; investigating it is not. Run experiment 005 by hand early, two sessions each holding one character, and build only if it beats one writer with good voice sheets at equal cost.

## Vision
Characters are people with independent lives, not employees of the plot. Dialogue should emerge from relationships, immediate desires, misunderstandings and individual voices.

## Ideas
Maintain persistent identity (values, worldview, habits, memories, voice), current state (fatigue, immediate desires, preoccupations), knowledge boundaries (known, suspected, misunderstood, unknown), private motivation (fears, loyalties, insecurities), and evolving relationship dynamics. Give each actor incomplete knowledge; avoid leaking the author's desired outcome. Characters can be wrong, evasive, distracted, silent, or funny without trying.

## Proposed design
Input: shared situation plus private role-specific character context; a turn history contains only visible dialogue/actions. Independent actors respond naturally with brief lines/actions; conductor can allow interruptions, pauses, multiple participants, or scene termination. Novelist owns pacing and selection. Do not mechanically alternate lines forever or transcribe the simulation as finished prose. Record accepted changes to state only after integration.
Example: a late friend arrives after the others have eaten the shared fries. Start with "Glad you could finally make it." Let the late friend respond with their own context, not a script. Test whether natural relationship signals emerge.

## Test
Compare solo dialogue, independent role play and lead/partner refinement. Blind readers identify characters without tags where practical and report inferred relationships, humor, emotional authenticity and artificial exposition.
