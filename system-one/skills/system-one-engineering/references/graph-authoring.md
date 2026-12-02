# Graph-Based Case Authoring

Use this mode when several formulations compete for the same learning goal and the project needs a principled way to choose among them. The graph explores candidate cases; the [evidence graph](evidence-graph.md) tracks dependencies and what has been proved. Both can be plain tables. Neither requires a graph database, a particular model, or an automated runner.

## 1. Pin what the test must preserve

Start with a private [design card](case-design.md). Pin the contract, decision and consumer scope, decisive facts and authority, expected answer, invariant decisions, and a falsifier. Declare which inputs belong to authoring or development and which families remain untouched for confirmation.

Map the actual input path for each consumer. State carries evidence; questions express the decision contract and may be encoded, used as structured selectors, or held constant by a fixed backend. Keep routing tags, expected labels, family membership, and origin in the orchestration or custody layer. Check the serialized and tokenized inputs where available, rather than inferring the boundary from the public request shape. External tags must not steer the measured route unnoticed: hold the model, renderer, options, and relevant configuration constant across a paired comparison.

Look for unintended cues inside the visible input as well, including identifier prefixes, fact order, headings, and lengths. If an ID is not evidence and is not referenced by other fields, vary only that ID on a paired diagnostic set. Verify the token difference is confined to the ID span with the same attention mask, token budget, and no truncation change. If token counts or referenced evidence change, record the confound rather than attributing the result to the ID. Compare available scores and choices across decisions; a correlated cue alone is not proof that the model used it.

## 2. Expand only to distinguish live hypotheses

For each root, keep a stable ID and record each child’s parent, changed factor, expected invariant or decision shift, and disposition. Keep surface variants, semantic contrasts, and contract revisions distinct:

- A **surface variant** rephrases, reorders, or restructures the same evidence without changing its scope, authority, timing, or sufficiency. It should preserve the full reference vector.
- A **semantic contrast** changes one decision-bearing fact, such as evidence being absent rather than explicitly contradicted. It tests a new decision in the same family, not a competing paraphrase. Keep its planned contrast and any justified secondary effects visible to custody.
- A **question wording variant** belongs to a consumer that actually receives that wording. If it changes what is being asked, it is a contract revision, not a wording improvement; assess it separately.

Start with the smallest set that distinguishes the hypotheses. Add branches only if they test an unresolved mechanism, a missing contrast, or a suspected shortcut. Set a budget and stop when the criteria are met or the next branch would add no evidence. Versions and repetitions inside one family do not increase the independent sample count.

## 3. Select by evidence, not confidence

1. **Screen.** Reject malformed, over-budget, or materially easier formulations; verify the actual fact delta against the design card. One passing item does not excuse losing a required contrast or an invariant decision.
2. **Review blind.** Use the [project’s independent reading protocol](review-and-measurement.md). Use readers whose competence is supported for the exact contract and material; give them only the permitted packet, not branch labels, author keys, or student predictions. Require cited evidence or a statement of what is missing. Separate an allowed insufficient-evidence answer from an unresolved contract rule or a failed execution. Resolve disagreement by evidence and contract, not confidence or vote count.
3. **Choose or hold.** Among candidates that clear those checks, prefer the simplest formulation that preserves the intended difficulty and coverage. Repeated outputs can reveal instability; low entropy, when a comparable distribution is actually available, can still mean the teacher is confidently wrong. Neither is an admission criterion or a reason to remove valid uncertainty. Keep the branch decisions and reasons in the project record; do not silently discard failures or select a case because the student already gets it right. If no branch clears the checks, hold the family or revise the design before another round.

## 4. Hand off to the project’s training and evaluation

Use adjudicated hard labels if those are the supported targets. Soft targets are optional: require actual compatible per-option distributions, provenance, and validation on separate data before using them. Do not reconstruct probabilities from a chosen label, a written confidence statement, or token-level log probabilities that do not map to the head’s classes. The student encoder, loss, calibration, and latency targets belong to the project; no architecture or training run is implied by this workflow.

Keep authoring, tuning, and adjudication searches off the final evaluation families. Group descendants with their source family when [auditing partitions](review-and-measurement.md#audit-partitions-and-retain-repairs); identical hashes are not the only form of overlap. On untouched families, compare the pinned baseline and candidate with the same evaluator. Report the target decision, full vectors, critical regressions, and coverage separately. A score used to choose a branch is diagnostic, not independent confirmation.

When candidates will replace a bounded cohort in an existing composition, use [case transplant](case-transplant.md) to freeze the slot map and separate composition effects from a model intervention.

## Worked example: a fictitious library locker

A fictional library lends a locker only after its register confirms the locker is available for a specific time. Freeze one question about availability and an invariant decision about the branch location. The baseline contains a current register entry confirming availability. Move that entry earlier in a surface variant without changing its content: both answers should stay the same. In one semantic contrast the register explicitly lists the locker as occupied; in another, the register page for that time is missing. Those contrasts distinguish negative evidence from missing evidence while leaving the branch location unchanged. A rewrite that adds “the locker is free” to the request is not an equivalent improvement: it adds a new claim. If a reader calls both contrasts unavailable with high confidence, investigate the evidence distinction rather than choosing the formulation with the most confident answer.
