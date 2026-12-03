---
name: system-one-engineering
description: Design, author, and validate case families, reference labels, and evaluation plans for compact System 1 decision models. Use for observed decision failures, out-of-fold error analysis, minimal pairs and controlled contrasts, label audits, blind label review, graph-based formulation selection, teacher-labeled training sets for distillation, controlled case transplants, and targeted improvement with regression checks. Not for correcting one disputed item after a reader disagrees, integrating or hosting a decision-model SDK or runtime, or diagnosing the environment.
metadata:
  short-description: Author and validate System 1 decision cases
  version: "0.4.0"
---

# System One Engineering

The product of this work is a student that decides better where its consumer needs it: cases a System 2 teacher labels reliably, a training lot built from them, and a held-out measurement that shows the gain. Work on the decision the consumer needs, not on making a benchmark easier. Reviews, records and checks exist only to keep that result true. Follow the project's contract and its own rules for admission, reader and teacher calls, data sharing, training, and promotion; this skill grants none of them. It is not for correcting or certifying one existing item after a reader disagrees (use a case-correction method such as `llm-case-correction` where available), integrating or hosting a decision-model SDK or runtime, or diagnosing the environment.

Before step 1, read the project's System 1 profile when it names one for its model, contract, or consumer, usually in its agent instructions, and apply it only to that project. Without one, take labels, decision heads, and gates from the project's own contract; do not assume them or carry them over from another project.

Terms: the *student* is the compact System 1 model being trained or evaluated; a *teacher* is the slower reasoning model, the System 2, that produces reference labels; *readers* judge a state without the author key; *custody* holds what readers must not see.

## Take the shortest falsifiable path

At each workflow step, name the claim the work now rests on and the cheapest observation that could prove it wrong, and run that one. If the claim survives, advance: write the family, label it, hand it to training, measure. If it fails, repair that link and no other.

- Do not run a check that cannot change the next action.
- Order checks by cost: a deterministic check on the text before a model call, one family before a battery, a run on development material before a held-out run.
- Set the budget before exploring (variants, repetitions, rewrite rounds) and stop when it is spent.
- Every round ends in one of the artifacts that step 7 lists or in one named claim that failed. A round that would only analyze earlier analysis is a stop signal: say what is missing and escalate.

## Accepted work stays closed

A review or test that passed is finished. The urge to run it again for reassurance is the failure this section prevents.

- **Know what a pass is.** A check passed when its own criterion was met. Reader agreement with an open rule gap, a result from a failed control, or a reading by an unqualified reader is not a pass. A label audit that the user asks for, or that observed errors prompt, is new work, not a rerun.
- **Reopen only on a named change.** An accepted result holds until something it was computed from changes, such as the state text, the contract or criteria, the reader packet, the split, the metric, the software, the model or its settings, or until new evidence contradicts it. Doubt without evidence, a new session, a resumed task, or a wish for more certainty is not a change.
- **Say what changed before any rerun.** Before repeating a review or test, state which input changed since the accepted result and which claim the new run could refute. If nothing changed, cite the accepted result and move on.
- **After a fix, check the fix.** A correction reopens the corrected link and what depends on it, not the whole artifact. One finding gets one repair and one check of that repair.
- **A clean pass ends the reviewing.** Do not ask for a second confirmation of a pass, and do not add a reviewer or a round because the first one found nothing. The independent readings a project's protocol requires, and the repetitions declared in a budget to measure stability, are parts of one review, not repeats of it.
- **Notice the loop.** The same check run twice on the same inputs with the same result is a loop. Stop, advance with the accepted result, or escalate the one thing that blocks.
- **Leave one line per accepted result** where the project keeps its records: what was checked, on which version, and the result. On resumption, read those lines, confirm that the inputs still match, and do not derive the results again.

## Workflow

1. **Specify the failure.** Name the exact decision, expected → observed direction, why it matters to the consumer, and the evidence for that claim. Separate a suspected model error from a bad label, ambiguous rule, unclear case, or transport/evaluator error. For each suspected cause, look for a comparable correct case and say what would falsify the explanation. No comparable control is a gap, not a negative result.
2. **Write a design card before prose.** Fix the decision question, relevant scope and exact effect, necessary facts and their sources, factor to vary, expected direction, invariant decisions, permitted secondary changes, and failure oracle. Keep the card private. See [case design](references/case-design.md) for a reusable card and a worked example.
3. **Author a family, not a pile.** Pair a baseline with a minimal contrast and an invariance control when useful. Change one decision-bearing factor for causal claims. Check the actual facts that changed, not just the intended delta. When several factors move, mark the item diagnostic or rewrite it; do not call it an isolated proof. Check lexical shortcuts, paraphrase, evidence source, temporal scope, and the balance between affirmative, negative, and unresolved outcomes. Keep coverage targets separate from the labels that the evidence supports. When the state depends on tool or application observations, use [cases grounded in simulated execution](references/execution-grounded-cases.md).
4. **Separate state, design, and judgment.** A reader sees only the state, canonical contract, and reading instructions. Custody holds provenance, family map, author key, target heads, and expected deltas. For independent authorship, give the author the contract and new design cards, not previous cases, keys, model outputs, or the other arm. Preserve the originals and freeze the round's inputs and acceptance criteria.
5. **Review before scoring.** Use the project's independent-reading protocol. Compare first sealed readings and resolve decisions by the cited facts and contract, not by seniority or the author key. Record state/evidence defects, disputed labels, rule gaps, and failure to preserve the original question separately. Agreement on a label does not close a material rule gap. Settle each label in one review round; reuse follows "Accepted work stays closed". A surface variant shares its root's reference only when its facts, read back, equal the fact plan and a reading without the key returns that reference; otherwise it is a new item to review. See [review and measurement](references/review-and-measurement.md) for release checks and score interpretation. Before expanding a new case battery or changing a rubric, use [authoring qualification](references/qualify-authoring.md).
6. **Build the training lot.** Admitted families whose permitted purpose is training form the lot, with their adjudicated labels. Use hard labels unless the teacher supplies real per-option distributions for the head's classes. Assign each family, with all its descendants, either to training or to held-out evaluation, and check the split for shared IDs, sources, families, and states with the offline auditor described in [review and measurement](references/review-and-measurement.md#audit-partitions-and-retain-repairs). Training runs under the project's own authorization; when it is not granted yet, deliver the lot and the measurement plan and name the pending decision.
7. **Tune one note; test the chord.** Evaluate the focal direction and the full decision vector, including regressions on invariant and critical decisions. For an intervention, compare pinned baseline and candidate on the same untouched held-out families. Keep design and tuning data out of that holdout. A gain in a rewritten or reused set is a development result, not independent improvement. If the held-out result does not show the gain, the claim that these cases teach the decision failed. Find which link failed, the explanation, the labels, the lot or the training, with the cheapest check, and do not write more variants of the same families. Held-out families whose errors inform the next specification become development material; the next confirmation needs families those errors never touched. Report the smallest justified next change and the evidence needed to adopt it. Finish with an observable artifact, such as a design card, family, review record, training lot, or measurement plan, or with a bounded escalation that names what is missing.

## Routes for specific situations

- **Several formulations of one case compete and the teacher's label depends on which one is used.** Use [graph-based case authoring](references/graph-authoring.md), the Best-of-N pipeline from a root request to the training lot. Keep orchestration tags outside model inputs. A formulation is ranked by teacher consistency only after it agrees with a reference fixed beforehand, never by student scores.
- **Replacing a bounded cohort of cases would test a repair hypothesis.** Use [case transplant](references/case-transplant.md). Keep the historical baseline and verify model improvement separately on untouched families.
- **A long investigation is being resumed and the next move is unclear.** Use [Grafo System One Engineer](references/evidence-graph.md), an evidence map in one table that names the next observation able to change the decision.
