# Decision intake: step 0 of the workflow

Step 0 puts a fixed set of answers on record before anything is written. Most of them usually arrive with the work, so read the incoming context first and decide from it whether an interview is needed. The interview exists to close what that context leaves ambiguous, absent or poorly explained; when it leaves nothing open, no interview runs. The questions come in two blocks. The **authorship block** applies whenever the work will write a case, a head, a label proposal or a label weight. The **boundary block** applies when a new model, new head, or material contract change has no settled decision boundary. Work that writes none of those parts and meets no unsettled boundary, such as an audit of existing labels or a measurement plan, needs neither block. Do not reopen an accepted spec or stop unrelated heads for a local gap.

## Identify first, then interview only the gaps

1. **Read the incoming context.** Before deciding whether to interview, read what came with the work: the request and its attachments, the conversation so far, and the project's profile, contract and records.
2. **Classify each question of the blocks that apply.** Give every question one of the four states below, with the passage it rests on.

| State | Criterion | What to do |
|---|---|---|
| Answered | A passage of the context states the answer, and you can point to it | Record it with its source; do not ask |
| Ambiguous | The context supports two readings, or two sources disagree | Ask, showing the readings or the conflict |
| Absent | No passage answers it | Ask |
| Poorly explained | An answer is there but is not enough to act on, such as "another model writes the heads" with no model named | Ask only for what is missing |

3. **Do not count an inference as an answer.** What the owner states in the request is an answer and is not asked again. What you infer from the context is absent. Two kinds of answer are never inferred: who writes or reads a part and with which model, and what the trainer does with a weight, which is read from the trainer or its loader. Your own row is an observation, not an inference: fill it from what your host reports. An author nobody recorded is unknown, never presumed.
4. **Decide whether to interview.** When every question is answered, there is no interview: record the answers and say in one line that none was needed and what the answers rest on. Otherwise interview the owner on the open questions only, in the order below, each with the reason it is asked, the readings, the conflict or the missing piece, and the options it allows. A boundary gap is asked only when it can change an action, a label or an evidence boundary. Do not add questions of your own.
5. **Record, then write.** The answers are on record, where [the record](#put-the-result-in-the-first-spec-or-pr) states, before any part is written, whether the context or the owner gave them. Skipping the interview never skips the record or [the separation the roster must show](#the-separation-the-roster-must-show).
6. **Keep it closed.** A recorded answer is read, not asked again. Reopen one only when what it states changes: an author, a reader or its model, what a head is, the values or the route of the weight, the teacher, or a boundary.

## Authorship block: who writes each part, and with which model

Nothing in scope is written, no case, head, label proposal or weight, while one of these four questions is not answered, by the context or by the owner.

1. **Heads.** In the project's words, what is a head, and what does writing one produce? For each head in scope, name its decision question, its option set, the criterion that assigns each option, where that text lives, and which of the student, the teacher and the readers receive its wording. Separate the written definition, which has an author, from anything trained, which has a recipe and no author. If the project uses the word for something else, record that meaning and which written artifact defines the decision: the separation below applies to that artifact.
2. **Label weight.** The weight of a label is one number, full or reduced, set by how many of its three readers return the option the case author proposed, as [review and measurement](review-and-measurement.md#weight-a-label-by-reader-agreement) states. Before any reader is called, record the value of full weight and the value of reduced weight; how the weight reaches training, such as the weight of the example in the loss; the field that carries it; and what the trainer does with that field, read from the trainer or its loader and not assumed. If nobody can say what the trainer does with it, the question stays open. Record too whether a label that adjudication settles may enter the lot, and with which of the two values: the count assigns it none.
3. **Teacher.** Who is the System 2 teacher: a model, with its vendor, exact identity and settings, or a person? What does it author in this project: reference labels, per-option distributions, label proposals, cases, or nothing yet? Who writes the instructions it runs under? Name every other row of the roster that the same model or person holds.
4. **Authors.** Fill one roster row for each part: the heads; the cases with their label proposals and weights, which are one part with one author; the teacher and its instructions; the three readers, none of which is the model that wrote the cases or the heads; and the held-out author that the workflow already requires. Each row names a person, as the owner chooses to name them, or a model with its vendor, its exact identity and the route it is called through. The agent applying this skill is an author like any other and fills the row of the part it writes with its own model.

### The separation the roster must show

- **Two authors.** Whoever writes the cases does not write the heads, and whoever writes a head does not write cases, label proposals or weights for it. Whoever runs step 0 may be either author: it records the answers, and the head author words the question, the option set and the criterion.
- **One author for a case and its proposal.** A case, the proposed label of each of its decisions and the proposed weight of each label come from the same author.
- **Another vendor first.** The head author is a person, or a model from another vendor than the case author's: for example, cases written with a Claude model and heads with an OpenAI, Gemini or Ollama-served model, or the reverse. A different model of the same vendor is a weaker separation: the owner chooses it knowingly and the record states the shared vendor. The same model is the same author, in any session.
- **A head is taken as written.** The case author writes against the head as its author worded it. A head that reads as unclear or incomplete is a rule gap reported to its author and to the contract's owner; the case author does not reword it.
- **A proposal is not a reading.** The proposed labels and weights, each with the decisive fact that supports it, are the author key: custody holds them and no reader sees them. The three independent blind readings of workflow step 5 admit each label and set its weight. The proposal is never one of those readings and never replaces them, also when the case author is the teacher.
- **No author is granted here.** This skill authorizes no call to another model. When the other author is not available under the project's rules, deliver the part your row covers and name the missing author; do not write both parts to keep the work moving.

The block closes when the four questions are answered and the roster shows different authors for the heads and for the cases, and three readers that are neither author's model. For a head that already exists, record who wrote it. When that author is the one about to write its cases, the owner decides which part changes hands; when it is unknown, the owner settles the row. Both happen before anything is written.

## Boundary block: read first, then ask only what changes the design

Skip this block when the project contract already answers these questions; read that contract instead.

1. **Consumer and action.** Who consumes this decision, and what action, explanation or audit record changes with each option? If a proposed head changes nothing, merge or omit it unless another legitimate consumer needs it.
2. **Observable evidence.** What reaches the consumer at the time of decision? Which sources are authoritative, current and complete for the scope? Name one fact that can settle the decision and one tempting fact that cannot. Never design around inaccessible information.
3. **Options and gaps.** Use the project's words. When an open-world three-way contract is useful, use support, refutation and insufficient evidence as distinct outcomes. An absent fact does not prove its opposite; an explicit negative can. If the evidence is clear but the contract gives no instruction, record the missing rule in the spec; do not silently label it as insufficient evidence. Record how conflicting evidence is handled, not just that it can occur.
4. **Dependency and precedence.** For each decision say whether it reads evidence directly or derives from other outputs. Write the exact precedence for incompatible findings and what remains visible even after the action is determined. Keep derived outputs visible when the consumer needs them; decide separately whether they require a learned head. Use a dependency table rather than a fixed number of heads.
5. **First falsifier.** Write one small family: an anchor, an admissible paraphrase, and a contrast that changes a decisive fact. The case author writes it, against the head as its author worded it. Name the expected change and the invariant outputs. For an unresolved policy, show the smallest concrete pair that makes the decision ambiguous and ask the owner which action is intended. Do not start a battery to settle a missing policy.

A boundary gap holds only the decisions it affects: continue on unaffected heads. The block closes when the affected decisions have agreed boundaries and their first contrasts are explainable; any remaining gap must name which decision it blocks and who owns it.

## Put the result in the first spec or PR

Record the answers where the project keeps such records: its System 1 profile when it names one, otherwise the first spec or PR.

For the authorship block, record the roster and, below it, one or two sentences each on what a head is, on the label weight, with its full and reduced values, its field and its use by the trainer, and on what the teacher authors.

| Part | Author: a person, or a model with vendor and exact identity | Route | Source of the answer |
|---|---|---|---|
| Heads | | | the passage, or the owner's reply |
| Cases, with their label proposals and weights | | | |
| Teacher | | | |
| Teacher's instructions | | | |
| Reader 1 | | | |
| Reader 2 | | | |
| Reader 3 | | | |
| Held-out families | | | |

For the boundary block, use one short row per decision: question; consumer and consequence; inputs and evidence authority; allowed options including missing, contradictory and unresolved evidence; dependencies and precedence; first contrast and invariants; open choice and owner if any. Link the private [design card](case-design.md) rather than expose reference vectors, lineage tags or grading keys in model input or a public PR. A spec and a reviewable family establish the intended behavior, not the student's measured capability; train and validate the student separately using independent families.

The open-world distinction is adapted from [ProofWriter](https://aclanthology.org/2021.findings-acl.317/). The intake, rule-gap handling and downstream-action questions are this skill's design adaptations, not capabilities demonstrated by that paper. The authorship block, the separation of the case author from the head author and the weight of a label by the agreement of three readers are this skill's own rules, not measured in a blind comparison.
