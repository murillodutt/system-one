# Release List

Source cycles for the `system-one` plugin and its `system-one-engineering` skill. Publication and behavioral qualification are assessed separately.

## 0.4.8 — 2026-12-05

- NEW: Step 0 identifies before it interviews. The agent reads the incoming context, the request and its attachments, the conversation and the project's profile, contract and records, and gives each intake question one of four states: answered, with the passage it rests on; ambiguous, when the context supports two readings or two sources disagree; absent; or poorly explained, when an answer is there but is not enough to act on. Only the last three are put to the owner, each with the reason it is asked.
- IMPROVED: No interview is a valid result. When the context answers every question, the agent records the answers with their sources, says in one line that no interview was needed, and goes on. The answers, the roster and the separation of authors are still required before anything is written, whether the context or the owner gave them.
- IMPROVED: An inference is not an answer. What the owner states in the request is not asked again, and what the agent infers counts as absent. Who writes or reads a part, with which model, and what the trainer does with a weight are never inferred; the agent's own row comes from what its host reports.
- FIXED: The intake of 0.4.7 ran as an interview whenever the work would write a case, a head or a weight, asked the owner to confirm every authorship answer the agent had drafted, and did not list the request, its attachments or the conversation among its sources.

The questions of the two blocks, the separation of authors and the weight rule are unchanged. This cycle changes the description, a step and a reference. Offline structural checks only; no blind comparison ran, so the behavior of 0.4.8 is not measured.

## 0.4.7 — 2026-12-04

- NEW: Authorship is separated. Whoever writes the cases does not write the heads: a case, the proposed label of each of its decisions and the proposed weight of each label come from one author, and the heads from another, a person or a model, preferably from another vendor. A different model of the same vendor is a weaker separation the owner chooses knowingly, and the same model is the same author in any session. The skill grants no call to the second author: when it is not available, the agent delivers its own part and names the missing one.
- NEW: The workflow has a step 0. Before any case, head, label proposal or label weight is written, the decision intake runs as one structured interview with the owner, with a fixed order, a status for every answer and a roster as its record. Its authorship block settles what a head is in the project, how a label weight reaches the trainer with the values of full and reduced weight, who the System 2 teacher is and what it authors, and who writes and who reads each part with which model.
- NEW: A label's weight is set by reader agreement. The case author proposes the option and the weight with the decisive fact that supports them, and the proposal stays in custody. Three independent readers, in fresh contexts that show neither the proposal, nor another vote, nor the case's family, each return an option and the fact they cite; none is the model that wrote the cases or the heads, they preferably come from three vendors, and a second context of one model is a repetition, not another reader. Three of three with the proposal admit the label with full weight; two of three admit it with reduced weight and mark the case for a review of the disagreement; fewer than two, also when the readers agree on another option, keep the case out of the lot and send it to adjudication by the cited facts and the contract. An empty, cut-off, refused or out-of-option reply is an execution failure that counts in the denominator and is not a vote.
- IMPROVED: The weight is one number on a hard label, never a per-option distribution. It never changes the option of a label and never enters what the student or the teacher reads; it travels only by the route step 0 recorded, and the training-link check compares the weights the trainer applied with the lot's. The count assigns no weight to a label that adjudication settles: such a case enters the lot only with a weight the owner recorded at step 0.
- IMPROVED: The intake's earlier questions are its boundary block, unchanged in content. The interviewer records the owner's answers and leaves the wording of a head to its author; the first falsifier family is written by the case author against the head as worded; an unclear head is reported as a rule gap, not reworded. A recorded intake is read on later work and reopened only when one of its answers changes, and work that writes none of these parts does not open the interview. The design card records the proposed weight and the identities of the case author, the head author and the three readers.
- FIXED: The label review no longer leaves the number of readers, and whether an author's model may read, to each project's protocol: the count of three readers that are neither author's model is the rule, and the project's protocol governs how they are called.

This cycle changes the description, the steps and the references. Offline structural checks only; no blind comparison ran, so the behavior of 0.4.7 is not measured. The separation of authors and the weight by reader agreement are adopted at the owner's direction and rest on no measurement.

## 0.4.6 — 2026-12-04

- NEW: Before the held-out run, review and measurement requires five checks: confirmation families written from the contract alone by an author that has not seen the lot or its generator; a count of the held-out decisions whose combination of decisive fact states the lot shows and does not show, reported apart; a memorization baseline keyed on that same combination; unseen names, in both directions and with known mirrors, for a decisive fact that reaches the student as a name; and a dry run of the validator and the scorer with a constant prediction.
- NEW: The packet of an independent author or reader states every condition its output is accepted or rejected on, with one exact name for each file, container and field and a closed vocabulary for declared facts. An output is not rejected under a rule its author did not receive.
- IMPROVED: Case design defines the coverage plan as the combinations of decisive fact states the contract distinguishes, and requires a field-by-field comparison of the two states of every contrast, by script where the states are structured.
- FIXED: A stable invariance signature no longer reads as a correct pair when both members repeat the same wrong answer, and a correct derived output no longer hides a critical error on an output that feeds it: both are reported.

These rules answer failures observed in one project when frozen students met a held-out set written by another hand; they are not measured in a blind comparison, and behavioral qualification is separate.

## 0.4.5 — 2026-12-03

- NEW: Graph-based case authoring forbids chance in every choice: no random draw, seed or position in a list settles a root's open choices, a variant, a winner or a held-out family, and a choice with no stated reason is recorded as unresolved.
- NEW: Held-out families follow a coverage plan written before training, and when a round changes one link the held-out cases of that link are counted before training against the declared comparison.
- IMPROVED: Each variant row states the reading risk its surface change tests, and a variant that only fills a slot does not count toward N. The planned roots are counted by reference class before the label review.
- FIXED: A tie in the ranking no longer advances a variant by order. The root's own formulation is kept and recorded as not selected, the root is held when its own formulation is not among the tied survivors, and the roots on which the ranking did not discriminate are counted in the report.

These rules answer observations from three rounds of one project; they are not measured in a blind comparison, and behavioral qualification is separate. The ranking criteria that would discriminate where teacher consistency saturates are not part of this cycle.

## 0.4.4 — 2026-12-03

- NEW: Decision intake for a new head, new model or unsettled contract, producing a short first specification and one discriminating case family.
- IMPROVED: The interview separates evidence absence from refutation and unresolved policy, distinguishes derived outputs from learned heads, and skips questions already answered by the project.
- FIXED: No implementation defect fix; the phase is limited to an unsettled decision boundary.

Behavioral qualification is separate. Established contracts and active runs are not changed.

## 0.4.3 — 2026-12-03

- NEW: Optional fact-first preparation in the graph root derives candidate labels from explicit facts and names the expected head-level change before drafting.
- IMPROVED: The preparation distinguishes refutation, insufficient evidence and rule gaps without moving labels into model input or adding an evaluation stage.
- FIXED: No defect fix; the procedure adds a narrow authoring option.

Behavioral qualification is not claimed. No dependencies or datasets are bundled.

## 0.4.2 — 2026-12-03

- NEW: The package carries `assets/diagram.webp`, an illustration of the graph-based authoring pipeline in its four stages, and the catalog README shows it in place of the logo. The logo files stay for the manifests.

The skill, its steps and its references are unchanged. The diagram illustrates the concept; where its wording differs from the references, such as soft-label distillation into a named encoder, the references govern: hard labels by default, and the student model is the consuming project's choice.

## 0.4.1 — 2026-12-03

Opened after reading what users and maintainers of eleven related projects wrote in their public GitHub issues and discussions. Most of what they report is already answered by a rule of the skill; this cycle adds the guards that were missing where a teacher is called repeatedly and where a trained student is compared.

- NEW: Before a reader or teacher route is trusted, one request is read as it was actually sent, with its reply: the instructions and option set that arrived, the model that answered, the decoding settings and the output limit. It is repeated only when the renderer, the client software or its version, or the settings change.
- NEW: A model comparison pins each model by the weights loaded, every component of a composite student included, and by its starting checkpoint, and measures a trained candidate as saved and reloaded. A gain no larger than the spread between repeated training runs of one recipe is not established; the spread is reported where the project authorizes the runs, or stated as unknown.
- NEW: The training link has cheap checks before a held-out run: the targets the trainer built equal the lot's labels on a sample, the loss is finite, and the student returns the lot's label on a few lot items and not a constant or near-uniform output.
- NEW: The training lot is counted by reference class of each head against the coverage plan, and states the teacher labels for training, including ones that began unlabeled, are audited as training material.
- IMPROVED: In the Best-of-N selection a repetition is a call that reached the teacher, with any response cache turned off for these calls; consistency is counted over the declared number of repetitions; and a repetition that is missing, empty, cut off by the output limit, refused or outside the option set is an execution failure, kept in the record and the denominator and never a vote.
- IMPROVED: Before aggregating, as many outputs as requests are confirmed, each output is joined to its state by an identifier the request carried and never by position, and each parsed answer is checked against its raw output.
- IMPROVED: The input budget is counted on the tokenized input each consumer receives, and the serialized-input check is repeated when the version of the software that builds the request changes.
- IMPROVED: After a failed confirmation, a reduced-lot training run on development material is named as a cheap test of whether more families of the same kind would help.
- IMPROVED: A blind comparison of two authoring workflows randomizes the order of the arms and reports a ceiling, not equivalence, when both arms meet every criterion on nearly every brief.
- IMPROVED: A metric declares its averaging; the deterministic scan of a state also looks for a model's own remarks about its rewrite; a field name joins the cues that can be tested; and a new timestamp or run identifier does not make the inputs of a repeated check new.
- FIXED: A teacher was taken as deterministic, with one repetition, on a declared temperature value; it is now established from two identical calls that reached the teacher and agreed.
- FIXED: A variant could be refuted as changing the meaning because of replies that never were answers; only valid answers refute a variant now, and one that loses repetitions to execution failures is held until the named cause is repaired.

This cycle changes the steps and the references; the description is unchanged. Offline structural checks only; no blind comparison ran, so the behavior of 0.4.1 is not measured. The added guards answer failures reported for other tools, under their versions and setups, and are adopted as hypotheses.

## 0.4.0 — 2026-12-03

Opened to put the product first: the skill carries an observed failure to teacher-labeled cases, a training lot and a held-out measurement by the shortest falsifiable path, and stops an agent from repeating reviews and tests that already passed.

- NEW: The entrypoint states the shortest falsifiable path: at each workflow step, name the claim the work rests on, run the cheapest observation that could refute it, advance if it survives and repair only that link if it fails. A check that cannot change the next action is not run.
- NEW: Accepted work stays closed. A check passed when its own criterion was met; it is reopened only when something it was computed from changed or new evidence contradicts it; a rerun first states what changed; a fix reopens only the corrected link; a clean pass ends the reviewing; the same check repeated on the same inputs is treated as a loop to stop. Each accepted result leaves one line in the project's records, which is what a resumed task reads. The review and measurement reference opens with the same rule.
- NEW: A workflow step builds the training lot from the admitted families whose permitted purpose is training: hard labels by default, whole families on one side of the split, and the split audited before use.
- IMPROVED: Graph-based case authoring is a four-stage pipeline, root, expansion, selection and distillation, with N formulations sized by the decision head and a declared budget of formulations, teacher repetitions, minimum consistency and expansion rounds.
- IMPROVED: Selection is Best-of-N with the cheapest check first: validation without a model call, agreement with the root's reference, then ranking by teacher consistency, with entropy as a tie-breaker. The reference is settled once per root by the label review, where 0.3.6 asked for a blind review of every candidate formulation and did not use consistency or entropy to choose. Roots of a planned contrast keep one surface form, and the ranking shapes training material only, never the held-out evaluation families.
- IMPROVED: A held-out result without the gain sends the work to find which link failed, not to more variants of the same families, and held-out families whose errors inform the next specification become development material.
- IMPROVED: A label is settled in one review round, and a surface variant shares its root's reference only when its facts equal the fact plan and a reading without the key returns that reference.
- IMPROVED: Grafo System One Engineer is one table of claims with a status, the evidence and the cheapest refuter, worked one ready row at a time. Case transplant states its hypothesis and refuter first and runs the whole composition once.
- FIXED: The evidence map no longer keeps node and edge vocabularies or an approval lifecycle, and the transplant no longer lists what a manifest binds; a permission the project has not granted is the missing input of a blocked row. Two passages that told the reader how to qualify this skill itself left the references.

This cycle changes the description, the steps and the references. Offline structural checks and one review of the diff by a reader that did not write it; no blind comparison ran, so the behavior of 0.4.0 is not measured. The Best-of-N stage layout follows an unpublished design from another team, received without measurements.

## 0.3.8 — 2026-12-02

- NEW: Review guidance for a reader request that carries several states: evidence identifiers are unique across the request, or each state goes in its own request.
- IMPROVED: The number of states per request is part of the frozen reader protocol.
- FIXED: A citation check could confirm that an identifier exists in the judged state while the reader drew the evidence from a neighboring state that reuses the same identifier; the guidance now closes that gap.

Offline structural checks only. No blind comparison ran in this cycle.

## 0.3.7 — 2026-12-02

- NEW: Add a portable case transplant method for targeted repair investigations, with a fictitious example.
- IMPROVED: Track equivalent replacements separately from a new composition; select donors before scoring and measure the integrated package.
- FIXED: A score on a replacement composition no longer stands in for evidence that a changed checkpoint improved on held-out families.

Structural checks do not establish behavioral gain. No blind comparison ran in this cycle.

## 0.3.6 — 2026-12-02

- NEW: Graph-based case authoring compares competing formulations within the existing skill, with a fictitious worked example.
- IMPROVED: The workflow distinguishes surface variants, semantic contrasts, and contract changes, and checks what actually reaches each model rather than assuming request fields are encoded.
- FIXED: Consistency and confidence cannot substitute for independently reviewed evidence; optional soft targets are not assumed to exist.

This cycle includes offline structural checks only. It was not measured in a blind comparison.

## 0.3.5 — 2026-12-02

- NEW: Grafo System One Engineer adds a resumable evidence graph inside the existing skill.
- IMPROVED: The graph links reader competence, authorization, first-output transport, reference custody, and scoring without repeating applicable proof.
- FIXED: The graph example makes clear why a transport canary cannot qualify semantic reading and why a replacement score cannot amend the historical baseline.

Source checks do not qualify behavior. The new mode has not been measured in a blind comparison.

## 0.3.3 — Closed on 2026-12-01

Opened on 2026-12-01 to make the catalog installable from a public Git repository. The skill's description, steps and references did not change.

- NEW: The package carries the MIT License, in the catalog and in the plugin folder, and both manifests state the author, the license and the repository.
- NEW: The catalog is laid out as the root of the public repository `https://github.com/murillodutt/system-one`, which both hosts add by `murillodutt/system-one`.
- IMPROVED: The READMEs give the public installation commands first, keep the local path as an alternative and tell users to install by the full identifier `system-one@system-one-catalog`, because another public plugin shares the name `system-one`.

## 0.3.2 — Closed on 2026-12-01

Opened on 2026-12-01 to fix how the references cite their sources, after each cited source was read again in full.

- FIXED: The case design reference no longer credits Nimble's pilot file with mechanics it does not hold. It now cites the pilot, the scaled pipeline and the curation notes for what each contains, and says which rules are this skill's own because Nimble does the opposite: it drops a family whose label does not change, trains on the deletion variants in its pilot and publishes the certificate beside the state.
- FIXED: The AnyS1 note no longer says the code diverges from the paper in three places. It states that the snapshot has no execution, verifier, split, evaluation or test code, separates the missing "none of the above" option from the invented generic options, and adds two facts: a reversal leaves the middle option of an odd set in place, and the parser turns a malformed teacher answer into an option.
- IMPROVED: The first-option default is cited at the compiler template that produces it, not only at one generated example.
- IMPROVED: Passages that follow the upstream System One skill now cite the file they follow where they stand, and the references say which parts are this skill's own, such as the valid-equivalent reviewer answer and the three-way split of `unknown`, abstention and execution failure.

Outside the package, the eval runner compares arms by case next to the comparison by grader, checks the judge's returned model against the pinned judge, lists what a round is missing and exits 1 on `report --require-complete`, and `verify` flags another skill named `system-one`. The existing tests pass unchanged, and eight new tests cover these runner checks. The plugin and the catalog pass `claude plugin validate` with only the admitted warnings. The references' text changed, and behavior was not measured. The hosts still have 0.3.1 installed.

## 0.3.1 — Closed on 2026-12-01

Opened on 2026-12-01 to fix the findings of a review of 0.3.0.

- IMPROVED: The skill reads the project's System 1 profile before its first step, not after the steps, and defines student, teacher, readers and custody, which the references use.
- IMPROVED: Step 6 points to the offline split auditor before a split is admitted. Its reference states that partitions and identities are compared exactly and that each row carries one source and one family.
- FIXED: The review and measurement reference no longer speaks of a v0.1 workflow or of two authoring arms that only the originating project defined.
- FIXED: The split auditor reports a blank line or an over-deep JSON row as an invalid manifest (exit 2), instead of a misleading key error or a crash with exit 1, the code for overlap. It accepts a UTF-8 byte order mark and names the reason when a manifest has fewer than two partitions.
- FIXED: The closed entries of this list no longer carry file paths of the originating project.
- FIXED: The package folder no longer holds `.DS_Store` files, so `claude plugin validate` shows only the admitted warnings.

Outside the package, the eval runner's `verify` now flags a skill listed under a plugin-qualified name, such as an installed `system-one:system-one-engineering`, and `report` takes the targeted graders from the freeze. New automated tests in `tests/` cover the auditor and the runner with the standard library and no model call. The plugin and the catalog pass `claude plugin validate` with only the admitted warnings. The skill's text changed, and its behavior was not measured: a fair blind round against 0.2.0 first needs new versions of the four cases that assume the LAYA profile, and a case for reading a named profile, with calibration that calls the judge. The hosts still have 0.3.0 installed.

## 0.3.0 — Closed on 2026-12-01

Opened on 2026-12-01 to give the skill its own repository and plugin. The method is that of 0.2.0; what changes is the packaging and the removal of the bundled LAYA profile.

- NEW: The skill ships as the `system-one` plugin for Claude Code and Codex, with the local catalog `system-one-catalog`, both manifests and the System One logo. Invoke it with `/system-one:system-one-engineering` in Claude Code or `$system-one-engineering` in Codex, or let the host choose it from the description.
- IMPROVED: The skill reads the System 1 profile a project names for its own model, contract, or consumer, and applies it only to that project. Without one, it takes labels, decision heads, and gates from the project's contract.
- IMPROVED: The LAYA profile for James/Belt left the package. The mini-brain-jev project, which owns that contract, its paths, and its gates, now keeps it as a project document and names it in its agent instructions. The references no longer mention LAYA.
- IMPROVED: Codex can choose the skill implicitly, and its interface shows the logo and brand color.

The plugin and the catalog pass `claude plugin validate` with only the admitted warnings (missing author and license, and the catalog's `policy` field), and Codex lists the skill folder with its description. The plugin was not installed in either host, and its behavior was not measured again; the measured behavior is that of 0.2.0.

## 0.2.0 — Closed on 2026-12-01

Opened on 2026-11-30.

- NEW: Qualify authoring before scaling: challenge the reviewer with supported, contradicted, and not-demonstrated answers, without changing the student's label set.
- NEW: Separate question-only and state-only contrasts; track independent families, states, judgments, requests, repetitions, and omitted units separately.
- IMPROVED: Distinguish reading a claim from verifying its effect. An unresolved deterministic check must not select a default option, and a missing required control cannot pass through an aggregate score.
- IMPROVED: Compare authoring workflows on matched briefs with blind outcome review and keep a challenge sample separate from ordinary coverage.
- FIXED: The LAYA profile no longer assumes a confidence threshold. R picks the highest-probability option per head, and the James policy receives only the 16 choices.
- FIXED: Question-only contrasts are limited to readers that receive the question. For the A0, which reads only the state, every decision change is a state change.
- NEW: A student profile for R: what it reads, the 8,192-token limit without truncation, and why public "Laya" numbers do not apply.
- IMPROVED: The LAYA profile defines the two authoring arms and the 21-anchor fidelity track and cites their protocols. Authors never open the DEV.
- IMPROVED: Each head is judged by its own criterion. The `Direct_sufficiency` wording that refers to earlier answers is a candidate `contract_gap`.
- IMPROVED: The AnyS1 source note separates the pinned code from the paper on run merging, the action prefix, and "none of the above".
- NEW: Check a written family against its card: a planned fact vector read back from each state, decisions that must change and stay, every option reachable across the set, contrasts in both directions, and distractors that sometimes agree with the answer.
- NEW: Separate surface from reasoning variants, and test template diversity and a cue-only baseline before counting scenarios.
- IMPROVED: Calibrate the reviewer with a fourth answer, a valid equivalent, and name agreement metrics by their reference.
- NEW: Before reading, scan states for authoring echoes and build the reader packet from an allowlist with an invariance canary.
- NEW: Report complete families against their expected members, per-case discordance as a sensitivity, lineage in out-of-fold splits, and cross-fitted bias or decoding adjustments.
- IMPROVED: Transport rules: malformed output never becomes an option, retries only for transport after reconciling unknown effects, and frozen denominators with `not_run`. Reproduce an admitted result before trusting a changed metric, and set a rewrite limit before revising rejected cases.
- IMPROVED: Record who produced each label, count what a consensus filter discards, and check sources against their recipes before citing them.
- IMPROVED: The description names concrete triggers and what the skill is not for; each run ends in an observable artifact or a bounded escalation.

This is a local source revision. The fixes and additions above come from the P0 corrections and P1 contributions of a laboratory study kept in the originating project, reviewed in a bridge with an independent reviewer. That project keeps the snapshots `0.2.0-pre-p0` and `0.2.0-post-p0` before each step, and `0.2.0-evals-001` as the measured candidate. A blind development comparison with `0.2.0-pre-p0` (S1E-EVALS-001: 19 cases, one Codex run per arm, a Claude grader) met all 13 targeted checks against 6 for the snapshot. On the 50 regression controls both met 48, with one loss and one gain. In five repeat runs, both versions met the lost control 4 times out of 5, which reads as run variation rather than a regression. Trigger probes fired on all 10 intended requests and on 2 of 10 near misses, against 4 for the snapshot. This is a development result. It does not qualify authoring in real rounds or show an effect on the student.

## 0.1.0 — Closed on 2026-11-30

Opened on 2026-11-30.

- NEW: Turn an observed System 1 decision failure into a design card, a minimal contrast, and an invariance control. Check which facts actually changed before claiming that a contrast isolates one factor.
- NEW: Separate case authoring, custody, independent reading, and adjudication. Review rule gaps and fidelity to the original question separately from label agreement.
- NEW: Evaluate a targeted correction on the focal decision and the full decision vector, including critical regressions. Keep held-out families out of design and tuning.
- NEW: Use a separate LAYA profile tied to the canonical 16-head contract. Distinguish consent from effect readiness and inconclusive evidence from ambiguity in the rule.

- NEW: Author evidence-bearing cases from a small verified simulation, record scenario and answer provenance separately, and test for premature evidence and wording shortcuts.
- IMPROVED: Separate fixed-contract model comparisons from adapted-system comparisons and check the adapter before attributing failures to the student.

- NEW: Test jointly necessary evidence with exact one-span deletions, keep fact-to-rule label certificates private, and check split overlap at the row, source, family, and state levels.

- NEW: Audit supplied split metadata offline for duplicate IDs and cross-partition source, family and state overlap, without reading labels or case text.
- IMPROVED: Separate exact rules from semantic decisions, observable verdicts from action authority, and semantic uncertainty from abstention or execution failure. Compare singleton and batched requests without conflating them with model changes.

The skill structure, reference links, and LAYA contract hash were checked locally. The two authoring lots have not been used to qualify the workflow. No publication or installation outside the project was performed.
