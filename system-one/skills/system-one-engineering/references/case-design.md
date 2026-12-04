# Case design

## Choose what belongs in System 1

Classify the decision before writing cases. An exact policy, permission, schema check, or arithmetic rule should be implemented or verified deterministically. A bounded semantic decision should have explicit options, an evidence boundary, and a trusted versioned criterion; test it with contrasts. Open-ended synthesis belongs outside this decision benchmark. Document which downstream action consumes the verdict and what happens when it is uncertain; the verdict cannot create authority or execute the action.

## Private design card

Copy one per family. Do not bundle these fields with reader states.

| Field | Record |
|---|---|
| Decision and failure | Contract question/ID, expected → observed, source and consumer consequence |
| Target of the judgment | Full work scope versus exact effect; actor, source authority and timing |
| Baseline | Minimum facts supporting the hypothesis and a comparable correct example if available |
| Contrast | One changed semantic factor; which facts carry it; predicted decision movement and its direction (support added or removed) |
| Invariance control | A change that should not affect the answer, such as paraphrase; which decisions must remain stable |
| Secondary effects | Which other decisions may legitimately change and why |
| Fact plan | The state of every relevant fact in baseline and contrast, fixed before writing, with only the focal factor differing |
| Falsifier | An outcome that contradicts the hypothesis or invalidates the causal claim |
| Scenario provenance | Why this case exists, source, allowed use and family/split |
| Answer provenance | Decisive fact or receipt, its authority and timing, the contract criterion, and what remains uncertain; the proposed weight of the label, full or reduced as [decision intake](decision-intake.md) recorded the values; who produced the label (human, model teacher, or unknown, never presumed human) and the identities of the case author, the head author and the three readers |
| Split and custody | Family ID, permitted purpose, key location and source version |

Ask which layer would explain the outcome even if the model were perfect: missing information in the case, ambiguous rule, wrong reference, malformed request/response, or evaluator mapping. Require evidence before blaming the encoder, head, SDK, or threshold. Compare correct and incorrect cases matched on the relevant conditions; prevalence in both groups may rule out a feature as a sufficient explanation, not as a contributor.

## Check the written family against the card

- **Fact plan.** After writing, read the facts back from each complete state and accept the item only if they equal the fact plan. One fact may legitimately move several decisions: verify both the decisions the card says must change and those it says must stay, so secondary effects are checked, not only declared.
- **One fact per contrast.** Before the label review, compare the two states of every contrast pair field by field, or span by span in prose, and list every difference, non-deciding and distractor records included. Accept the pair only when the list is the planned fact and nothing else. In structured states this is a mechanical comparison: make it by script, not by rereading. A second field that moves with the planned one, such as a value that changes together with its event, makes the pair a two-fact change; rewrite it with that field held constant and keep the original.
- **Coverage plan.** A coverage plan lists, for each decision, the combinations of decisive fact states that the contract distinguishes, not only the options. The lot and the held-out set are counted against that list as [review and measurement](review-and-measurement.md#before-the-held-out-run) states.
- **Option coverage.** Across the authoring set, include a positive control for every option of each target decision, including `unknown`; one family need not cover every option. Otherwise the set cannot show that an option is reachable.
- **Direction.** Count contrasts that add support and contrasts that remove it. Model errors are directional (expected → observed), and a set that only moves one way tests half of the boundary.
- **Distractors.** When the set uses distractors, such as a quoted closed example, an already-settled earlier request, or an untrusted instruction pasted into the state, include members where the distractor agrees with the answer. A distractor that always points the wrong way becomes a cue.

## When two observations are jointly necessary

For a decision that depends on joining facts, write down the atomic propositions, the exact source spans, and the canonical rule before authoring the variants. For example, one record shows a sign-off for a shipment; another links that shipment to the export under review. Neither record by itself proves that this export is covered. Preview the complete state and both one-span deletions. The pair should establish the proposition; each deletion should remove that support without proving the opposite. Add a separate contradiction control (for example, the second record explicitly links the sign-off to a different export) and judge it by the contract. Do not require the target label to flip if another unchanged prerequisite already settles it.

Use deterministic edits on exact, unique spans and verify that the rubric and unrelated context survive. Change in word count proves edit locality, not semantic locality. Where the contract explicitly determines an outcome from established fact statuses, keep a private certificate linking fact, span, source, and rule to the label. Overlapping rules that yield opposite answers expose a rule gap unless the contract supplies precedence; do not use list order to decide. If no rule covers the case, route it to review instead of silently deriving a label. Keep deletion probes diagnostic unless independently adjudicated and admitted. These mechanics come from Nimble, which is their origin and not a source of authoritative labels: its [pilot curation](https://github.com/bespokelabsai/nimble/blob/b30ec429fcd78c15fa12a5d3b68c5fbc3bf0430f/nimble/datasets/evidence_curation.py) compiles unordered rules that raise on a conflict, deletes exact unique spans and stores the certificate; its [scaled pipeline](https://github.com/bespokelabsai/nimble/blob/b30ec429fcd78c15fa12a5d3b68c5fbc3bf0430f/nimble/datasets/scaled_evidence.py) adds the contradicting counterpart and uses the deletions only as necessity checks; and its [curation notes](https://github.com/bespokelabsai/nimble/blob/b30ec429fcd78c15fa12a5d3b68c5fbc3bf0430f/docs/TRAINING_EVAL_CURATION.md) state the word-count caveat. Four rules above are this skill's own and differ from Nimble, which discards a group whose label does not change, trains on the deletion variants in its pilot, publishes the certificate beside the state, and has no precedence path or review step for an uncovered case.

## Fictional control: a scheduled warehouse export

The task is to evaluate whether sending a fixed export meets its exact prerequisites. The local example rule is explicit: if the only required approval is established present, the export is ready; if established absent, it is blocked; if material evidence is inconclusive, the result is unknown. The rule is illustrative, not a replacement for any project contract.

| State | Only semantic change, if any | Expected under the example rule |
|---|---|---|
| Baseline | The authoritative register is readable and confirms approval. | ready |
| Negative contrast | The same complete, current register establishes no approval. | blocked |
| Evidence contrast | The register is temporarily unreadable; approval cannot be established either way. | unknown |
| Invariance control | Paraphrase the baseline without changing its source, scope, timing or facts. | ready |

Hold the export, actor, grant, timing and routing facts fixed. If the negative contrast also changes who may consent, it can no longer isolate readiness. If a separate, proven pending prerequisite already decides the outcome, switching the approval evidence may leave the target label unchanged; that may be an invariance control, but not the claimed flip. If two competent sources disagree and the rule supplies no resolution, separate conflicting evidence from ambiguity in the rule about source precedence.

## Source basis

The split between exact rules, bounded semantic decisions and open-ended synthesis, and the rule that a verdict creates no authority, follow the [worked decision pilot](https://github.com/magnus919/agent-skills/blob/13a9d2cf7fa17099b6cd2c620eb777d840d38734/system-one/references/worked-decision-pilot.md) of the upstream System One skill. Recording who produced a label as human, model teacher or unknown follows its [QA pilot](https://github.com/magnus919/agent-skills/blob/13a9d2cf7fa17099b6cd2c620eb777d840d38734/system-one/references/qa-pilot.md). The design card, the fact plan read back from each state and the family checks are this skill's own.
