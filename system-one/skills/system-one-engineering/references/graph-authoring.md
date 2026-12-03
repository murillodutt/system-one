# Graph-Based Case Authoring

Use this pipeline when a case can be written in several ways and the teacher's label depends on which formulation is used. It has four stages: root, expansion, selection and distillation. Each root request opens a small graph of formulations, one formulation wins, and the winners form the training lot. A plain table holds the graph; no graph database, runner or particular model is needed.

The pipeline takes the shortest falsifiable path. Each stage rests on one claim and names the cheapest observation that can refute it. Checks run in order of cost. A refuted claim sends the work to the stage that owns it, not to another round of the same stage.

## 1. Root: one request, one reference

A root is one base request: the `state` the model reads, the `questions` it answers, and a `tag` that only the orchestration layer uses. Write its private [design card](case-design.md) first: the decision, the decisive facts and their authority, the expected answer, the decisions that must not change, and the falsifier.

- **Keep the tag out of the input.** Routing tags, expected labels, family membership and origin never enter the tokens the teacher or the student reads, in training or in inference. Check the serialized input of each consumer once, and again only when the renderer or the request shape changes. Questions reach a consumer only if its input path encodes them; a fixed backend may hold them constant.
- **Fix the reference once.** Settle the root's reference vector before expanding, by the workflow's label review: independent sealed readings under the project's protocol, with any disagreement, including one between the teacher and the card, resolved by cited facts and contract. A root whose reference cannot be settled is a rule gap or an unclear case; it does not enter the graph.
- **Declare the budget.** State N formulations per root, k teacher repetitions per formulation, the minimum consistency a winner needs, and the number of expansion rounds, one by default. When the teacher is deterministic under the project's settings, k is 1.

Claim: the state carries exactly the facts the card planned, and the reference follows from them. Cheapest refutation: read the facts back from the state against the card's fact plan, before the label review.

## 2. Expansion: N surface variants, sized by the head

Write formulations of the root that change wording, order or structure and keep every fact with its source, scope, timing and sufficiency. The root competes as one of the N. Size N by the hardest decision head the root exercises: 2 to 3 for a closed choice that one decisive fact settles, 5 or more for interdependent criteria, an ordered rubric or a subtle rule. These are starting values, not measured optima; a project with its own evidence uses that.

Only surface variants compete. Two other kinds of change leave the competition:

- A **semantic contrast** changes one decision-bearing fact, such as evidence being absent rather than explicitly contradicted. It tests another decision of the same family, so it is a new root with its own reference, planned on the design card.
- A **question change** that alters what is asked is a contract revision. The contract's owner decides it; this pipeline does not. Reword a question only for a consumer that actually receives the wording.

Keep one row per variant: its root, the surface factor changed, and what became of it. Variants and repetitions of one root belong to one family: they add no independent samples, and they never sit on both sides of a split.

Claim: each variant says what its root says. Cheapest refutation: the validation that opens stage 3.

## 3. Selection: Best-of-N, cheapest check first

Run the checks in this order. A variant that fails leaves at that check, with the reason in its row.

1. **Validate, with no model call.** The request is well formed, uses the exact option set and fits the input budget. The facts read back from the state equal the root's fact plan. No tag, label, family name or other authoring cue is visible. The variant is not materially easier: the decisive fact is not restated as a conclusion, and the tempting wording, distractors and near-miss material the card planned are still present.
2. **Agree with the reference.** Have the teacher answer each surviving variant k times under the same fixed instructions, without the key or the variant names. A variant whose most frequent answer vector differs from the root's reference is refuted as a surface variant: it changed the meaning or made the case ambiguous. If every formulation departs from the reference, then the reference, the card, the expansion or the teacher's competence on this decision is in question: stop expanding and adjudicate the root by cited facts and contract. Do not write more variants to outvote a reference. When validated variants split for and against the reference, report the root as wording-sensitive.
3. **Rank the survivors.** Order them by consistency, the share of the k repetitions that return the reference vector. Variants within one repetition of each other are tied. Break a tie by lower output entropy on the target decision, H(P) = −Σ p(x) log p(x), only when the teacher exposes per-option distributions that are comparable across variants; otherwise keep the root's own formulation, or the first variant in the declared order.
4. **Advance one winner per root** if it reaches the declared minimum consistency. Roots that form a planned contrast keep the same surface form: advance the surface change that reaches the minimum on every root of the pair, so that the members still differ only in the planned fact. A surviving variant that did not win may serve as the card's invariance control, in the same family and the same partition. If no formulation reaches the minimum, hold the root. A further round needs a failure that named a specific cause a rewrite can fix, and room in the declared budget.

What the signals cannot do:

- Consistency and entropy rank formulations; they never set or change a label. A teacher can be confidently wrong, which is why a variant must first agree with a reference fixed before the ranking.
- When the reference is the insufficient-evidence option, the best variant is the one that returns that option consistently. A variant that makes the teacher sure of a definite answer has changed the case.
- Repetitions measure the teacher's stability on one formulation. They are not independent observations of the label, and a winner's consistency is inflated by having been selected on it.
- Selection may favor formulations the teacher finds easy. Count what it discards, by reason; whether it removed the hard cases is a hypothesis the held-out result tests.
- Student predictions select nothing. Do not choose a case because the student already gets it right, or drop one because it gets it wrong.

Claim: the winner states its root clearly enough for the teacher to return the reference reliably. Refutation: its consistency falls below the declared minimum.

## 4. Distillation: from winners to a measured student

- **Assemble the lot.** Each winner carries its root's reference vector. Best-of-N ranking shapes the training lot only: families assigned to held-out evaluation are admitted by the workflow's review and are not ranked by a model's consistency. Use hard labels by default. Soft targets are optional: they need actual per-option distributions compatible with the head's classes, with provenance, and validated on separate data. Do not reconstruct probabilities from a chosen label, a written confidence statement, or token-level log probabilities that do not map to the head's classes.
- **Split by family.** Group every descendant with its root's family, keep whole families on one side, and [audit the partitions](review-and-measurement.md#audit-partitions-and-retain-repairs); identical hashes are not the only form of overlap. Keep authoring, tuning and adjudication searches off the held-out families.
- **Train under the project's rules.** The student encoder, loss, calibration and latency targets belong to the project, and so does the authorization to run. When the teacher's targets are fixed distributions, minimizing the Kullback-Leibler divergence to them equals minimizing cross-entropy against them.
- **Confirm on untouched families.** Compare the pinned baseline and the trained candidate with the same evaluator. Report the target decision, full vectors, critical regressions and coverage separately. A score that helped choose a variant is diagnostic, not confirmation.

Claim of the whole pipeline: these cases teach the decision. Refutation: no gain on the held-out families, or a regression on a decision that had to stay. Then find which link failed, the failure explanation, the labels, the lot or the training, with the cheapest check, and do not expand the same roots again. Held-out families whose errors inform the next specification become development material; the next confirmation needs families those errors never touched.

When winners will replace a bounded cohort in an existing composition, use [case transplant](case-transplant.md) to separate a composition effect from a model intervention.

## When an observed error points to a cue

Run this only when results suggest the model answers from something that is not evidence, such as an identifier prefix, fact order, a heading or a length. Vary only that element on a paired diagnostic set, holding the model, renderer, options and configuration constant. For an identifier that no other field references, confirm in the tokenized input that the difference is confined to the identifier span, with the same token budget and no truncation change. If token counts or referenced evidence also change, record the confound instead of attributing the result to the cue. A correlated cue is a lead, not proof that the model used it.

## Worked example: a fictitious library locker

A fictional library lends a locker only after its register confirms the locker is available for a specific time. The root holds a current register entry that confirms availability; its card fixes one question about availability, an invariant decision about the branch location, and the reference "available", settled by the label review. The head is a closed choice that one fact settles, so the budget is N of 3 counting the root, k of 5, a minimum of 4 agreeing repetitions out of 5, and one round.

Variant a moves the register entry earlier in the state. Variant b adds "the locker is free" to the request. Validation removes b before any model call: it restates the decisive fact as a conclusion, so it is easier and carries a new claim. The teacher returns "available" on the root in 5 of 5 repetitions and on a in 3 of 5, with two "unavailable". The root's own formulation wins; a falls below the minimum, and its row records that reordering the entry made the teacher unstable.

A register that explicitly lists the locker as occupied, and a register page that is missing for that time, are semantic contrasts. Each is a new root with its own reference, "unavailable" and the insufficient-evidence option, and each keeps the branch location unchanged. Both take the surface form that won on the baseline and must reach the minimum in it, so each pair differs only in the planned fact. If the teacher calls the missing-page root "unavailable" in every repetition of every formulation, nothing advances: the reference, the contract's treatment of missing evidence, or the teacher's competence on that distinction goes to adjudication. The whole locker family then goes to the training partition, and the student's result on untouched families shows whether these cases taught the difference between negative and missing evidence.

## Source basis and limits

The stage layout, with a tag kept outside the input, N sized by head complexity, selection by validation, consistency and entropy, and distillation from teacher targets, follows an unpublished pipeline design from another team, received without measurements. Binding the ranking to a reference fixed beforehand, the guard for the insufficient-evidence option, keeping one surface form across a planned contrast, limiting the ranking to training material, the rule that student scores select nothing and the starting values of N are this skill's own. None of it has been measured in a blind comparison.
