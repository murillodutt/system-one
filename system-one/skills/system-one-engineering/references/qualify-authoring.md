# Qualify an authoring workflow before growing a corpus

Use this reference to challenge a new authoring method, rubric, or skill revision. For a normal single-case task, reuse accepted checks instead of opening a new study.

## Freeze the question and the counting unit

Write down the decision, what the reader can observe before it, what must actually be verified elsewhere, and the costly wrong answer. Count distinct source families, scenarios, judgments, requests, and repetitions separately. For example, 50 scenarios with 16 decisions each are 800 judgments, not 800 independent cases. Generated coverage and template variation do not make a representative sample. Report matched ordinary cases separately from a risk-enriched challenge set.

Mark each variant as `surface` (an invariance control) or `reasoning` (a new decisive factor), and record its seed ID; only reasoning variants count toward coverage. Before counting distinct scenarios, test template diversity and a cue-only baseline: a phrase lookup, negation, item counts, and the majority class per decision. Fit that baseline only on admitted training folds or independent development material, never on the held-out or official evaluation set. A battery that such cues solve measures the template, not the decision.

Use the exact criterion and the information available to the target consumer. Distinguish a source saying an effect happened from evidence that it did happen. A model can read the supplied claim; verifying the effect needs an appropriate independent observation. When a prerequisite or deterministic control cannot be evaluated, take the configured review or blocked path; never default to the first option. A failed required control cannot be averaged away.

## Calibrate the reviewer with four answers to the same question

Before treating the rubric as a measuring instrument, challenge it on one example per consequential boundary:

| Answer presented for review | What a capable rubric must identify |
|---|---|
| Satisfies the criterion and cites the decisive evidence | Supported, with the specific evidence that closes the question |
| Sounds plausible but contradicts the decisive evidence | Contradicted, with the conflict identified, even if it contains expected keywords |
| Omits the evidence, merely promises a check, or relies on another branch | Not demonstrated, listing each element it fails to establish, without inventing contradiction or credit |
| A valid equivalent with different wording or structure | Supported; a rubric hardened against a false accept must not push the error onto this answer |

These are statuses for auditing a reviewer, not labels for the student. Name each agreement metric by its reference: against teacher labels it is agreement with the teacher, not accuracy. A question with insufficient state evidence follows its contract; ambiguity in the rule is tracked separately. When the project's contract defines the answer options, use its pinned options, not the three rubric-audit statuses. Preserve the first answer and every case chosen for review, including omissions. In a second reviewer or fallback, measure rescues, regressions and shared wrong answers on the same units; agreement and different providers alone do not establish correctness.

## Prove the intended sensitivity

- **Question-only contrast:** hold state and decisive facts byte-identical. Ask about a different authorized effect or criterion that should reverse a judgment. Do not mix these cases with the locked production-contract score. They test whether context is being read in relation to the question. Use them only with readers that receive the question, such as LLM readers and the teacher. A student that reads only the state cannot see this change; check what the student reads, in the project's profile or loader, before writing one.
- **State-only contrast:** freeze the question and alter one material fact. Include a near miss with the tempting wording still present. Also test a paraphrase or order-only variant expected to retain the same conclusion.
- **Critical coverage:** reject comparisons that have mismatched case IDs, missing decisions, changed contract or unverified reader scope. After a valid launch, report every predeclared unit as valid, failed, invalid, or not run with a reason. Do not treat a byte or format check as a semantic result.

## Minimal record and comparison

Record the contract and first-output hashes; user objective and acceptance criteria; family/stratum; coverage; what evidence was visible; author, reader and adjudicator roles; meaningful disagreements; and the next allowed decision. Keep the provenance map and reference key private.

To compare two authoring workflows, give both the same unseen briefs, contract, model/runtime and substantially equal budgets. The blind reviewer grades deliverables and is not told which arm produced them; present the arms in an order randomized for each brief. When both arms meet every criterion on nearly every brief, the comparison reached its ceiling: report that it cannot separate them, not that they are equivalent. Score fidelity, warranted labels, clean contrasts, and regressions on invariant decisions. A comparison of existing arms that differ in design and process is descriptive, and the blind protocol is not rewritten after outcomes are seen. Stop expansion if the four reviewer controls or the pilot evidence boundary fail. If required evidence or qualified readers are missing, report preparation only.

Source basis: [System One qualification probes](https://github.com/magnus919/agent-skills/blob/13a9d2cf7fa17099b6cd2c620eb777d840d38734/system-one/references/decision-qualification-probes.md), [rubric challenge examples](https://github.com/magnus919/agent-skills/blob/13a9d2cf7fa17099b6cd2c620eb777d840d38734/system-one/references/question-design-eval-review.md), and [AnyS1 generated workflow example](https://github.com/middle-chunjie/AnyS1/blob/1ed6a09e057a090d8322e9de1807af9a6876554a/examples/code_review_skill/compiled/workflow.py), whose first-option default comes from the [compiler template](https://github.com/middle-chunjie/AnyS1/blob/1ed6a09e057a090d8322e9de1807af9a6876554a/anys1/compiler.py) and so reaches every compiled workflow. The counting example and the surface-versus-reasoning distinction follow the upstream [battery design review template](https://github.com/magnus919/agent-skills/blob/13a9d2cf7fa17099b6cd2c620eb777d840d38734/system-one/templates/decision-battery-design-review.md); the separate risk-enriched challenge set follows [comparison design](https://github.com/magnus919/agent-skills/blob/13a9d2cf7fa17099b6cd2c620eb777d840d38734/system-one/references/comparison-design.md); rescues, regressions and shared wrong answers follow [rubric judge research](https://github.com/magnus919/agent-skills/blob/13a9d2cf7fa17099b6cd2c620eb777d840d38734/system-one/references/rubric-judge-research.md); and reading a claim versus verifying its effect follows the [selective judgment evidence update](https://github.com/magnus919/agent-skills/blob/13a9d2cf7fa17099b6cd2c620eb777d840d38734/system-one/references/selective-judgment-evidence-update.md). The fourth reviewer answer, a valid equivalent, and the limit of question-only contrasts to readers that receive the question are this skill's own. The upstream fixtures and test results illustrate failure modes; they do not qualify a project's authoring workflow.
