# Case Transplant for Targeted Model Repair

Use this method when observed failures justify replacing a bounded set of development or evaluation cases to test a repair hypothesis. A transplant replaces **cases in a new composition**, not weights in a model. Changing cases tests the composition; repairing the model requires a separate intervention and an independent measurement. Keep the original cases, references, scores, and checkpoint intact.

## 1. Diagnose before replacing

Name the decision direction, the affected cohort, the matched correct controls, and the expected effect of the proposed transplant. Reuse valid traces and compare failing and passing cases under the same pinned contract and route. Separate invalid labels, unresolved contract rules, serialization or evaluator faults, and genuine model misses. Fix a demonstrated pipeline fault at its source; do not replace cases to hide it. If the original case is valid and the model still fails it, retain that limitation as evidence even if it is absent from the new composition.

Declare one of two tracks for every slot:

- **Equivalent replacement:** Preserve the decision tested, scoped effect, decisive evidence structure, critical outcomes, and difficulty. Compare the original and replacement in a separate equivalence review. A new decisive fact, or the removal of an intended ambiguity challenge, cannot count as fidelity.
- **New composition:** Keep the target capability and planned coverage, but allow materially different cases. Call the result a score of the new composition, not a paired gain on the original cases.

## 2. Select donors without consulting their model scores

Write a private slot map before evaluating donors. Record each slot's source family, target decision and critical direction, difficulty and coverage requirements, permitted changes, invariants, and evidence for admission. Author alternatives with [graph-based case authoring](graph-authoring.md), or use an existing admitted pool with known provenance. Check state and contract compatibility through the actual input path. Keep retained state content and reference labels unchanged. Match replacements to the test obligations, not to the number of rows alone. If a required slot has no suitable donor, record it as open rather than filling it with an easier case.

Use the project's [independent reading and adjudication protocol](review-and-measurement.md). Keep the original key, slots, lineage, and predictions out of the blind packet. Resolve label disagreement and contract gaps before freezing the key; keep equivalence review separate. If donor predictions informed selection, flag the composition as adaptive. A run against an unadjudicated key may diagnose only what that candidate key implies, not establish an accepted score or release a model.

## 3. Freeze, measure, and retain the result

Freeze a new manifest that binds the retained set, old-to-new slot map, state and reference digests, contract, pinned checkpoint, evaluator route, expected case count, and critical error rules. Keep the map under custody. Verify retained inputs and references against the original, check duplicates and lineage, and distinguish independent authoring from untouched evaluation.

If needed, use matched isolated runs to localize interference. Then run the **entire frozen composition** on the pinned model and route, preserving the first output and failures. Never splice a prior score for retained cases to a fresh result for replacements. Report retained and replaced denominators, complete vectors, focal direction errors, and regressions on retained cases and other decisions. If the run fails, preserve it. A revision needs a distinct hypothesis and manifest; do not replace, relabel, resend, or omit cases simply to raise the score.

## 4. Confirm an actual model repair

Use the transplant result to decide which intervention to try. Keep every evaluation case and its descendants out of training. If the project admits a targeted training change, use separate families and a matched control when possible. To attribute gain to the intervention, compare the original and changed checkpoint on the **same untouched families** using the same contract and evaluator. Test the focal failure and the full decision vector, with critical regressions reported separately. No confirmation or promotion follows from a higher score on a different composition.

## Worked example: a fictitious print workshop

A routing model sends samples to either a standard tray or a manual inspection tray. Several cases about stacked samples omit whether the thickness limit applies per sheet or per stack. First locate whether that distinction is specified in the actual contract; if it is not, the ambiguity is a rule gap, not a student miss. A replacement that preserves the per-stack challenge changes the presentation while keeping the same decisive measurements. A thin single-sheet sample would test an easier question and cannot replace it in the equivalent track. Run the retained and replacement cases together. If that result motivates training, use separate sample families and compare both checkpoints on new, unseen stacks and on the decisions that must not regress.
