# Case Transplant for Targeted Model Repair

Use this method when observed failures point to a bounded set of development or evaluation cases whose replacement would test a repair hypothesis. A transplant replaces **cases in a composition**, not weights in a model. It can show that the composition was the problem; it cannot show that the model improved. Keep the original cases, references, scores, and checkpoint as they are.

## 1. State the hypothesis and what would refute it

Name the decision direction, the affected cohort, the matched correct controls, and the result of the transplant that would prove the hypothesis wrong. Then separate the causes with the cheapest evidence there is, the existing traces of failing and passing cases under the same pinned contract and route: an invalid label, an unresolved contract rule, a serialization or evaluator fault, or a genuine model miss. Fix a demonstrated pipeline fault at its source; do not replace cases to hide it. A valid case that the model still fails is a finding: keep it as evidence even if it is absent from the new composition.

Declare one of two tracks for every slot:

- **Equivalent replacement:** Preserve the decision tested, scoped effect, decisive evidence structure, critical outcomes, and difficulty. Compare the original and replacement in a separate equivalence review. A new decisive fact, or the removal of an intended ambiguity challenge, cannot count as fidelity.
- **New composition:** Keep the target capability and planned coverage, but allow materially different cases. Call the result a score of the new composition, not a paired gain on the original cases.

## 2. Choose donors before any model scores them

For each slot, write what its replacement must test: the target decision and critical direction, the difficulty and coverage it carries, the permitted changes, and the invariants. Author alternatives with [graph-based case authoring](graph-authoring.md), or take them from an admitted pool with known provenance. Match replacements to those test obligations, not to the number of rows. A slot with no suitable donor stays open; do not fill it with an easier case. Retained cases keep their state content and reference labels unchanged.

Settle the replacement labels once, under the project's [independent reading and adjudication protocol](review-and-measurement.md), with the original key, the slot list, lineage, and predictions kept out of the blind packet. Whether a replacement is equivalent to its original is a separate question from what its label is. If donor predictions informed the selection, say that the composition is adaptive. A run against a key that was not adjudicated diagnoses only what that candidate key implies.

## 3. Run the whole composition once

Fix the list of retained and replaced cases together with the contract, the pinned checkpoint, the evaluator route, and the rule for critical errors. Confirm that retained states and references are identical to the originals and that no donor shares lineage with a retained case. Then run the **entire composition** on the pinned model in one execution and keep its first output. Never splice a prior score for retained cases to a fresh result for replacements. Report retained and replaced denominators, complete vectors, focal direction errors, and regressions on retained cases and other decisions. A failed run stays on record. A revision needs a different hypothesis; do not replace, relabel, resend, or omit cases to raise the score.

## 4. Confirm an actual model repair

Use the transplant result to decide which intervention to try. Keep every evaluation case and its descendants out of training. If the project admits a targeted training change, use separate families and a matched control when possible. To attribute gain to the intervention, compare the original and changed checkpoint on the **same untouched families** using the same contract and evaluator. Test the focal failure and the full decision vector, with critical regressions reported separately. No confirmation or promotion follows from a higher score on a different composition.

## Worked example: a fictitious print workshop

A routing model sends samples to either a standard tray or a manual inspection tray. Several cases about stacked samples omit whether the thickness limit applies per sheet or per stack. First locate whether that distinction is specified in the actual contract; if it is not, the ambiguity is a rule gap, not a student miss, and no transplant is needed. A replacement that preserves the per-stack challenge changes the presentation while keeping the same decisive measurements. A thin single-sheet sample would test an easier question and cannot replace it in the equivalent track. Run the retained and replacement cases together. If that result motivates training, use separate sample families and compare both checkpoints on new, unseen stacks and on the decisions that must not regress.
