# Decision intake for the first spec

Use when a new model, new head, or material contract change has no settled decision boundary. Skip the interview when the project contract already answers these questions; read that contract instead. Do not reopen an accepted spec or stop unrelated heads for a local gap.

## Read first, then ask only what changes the design

1. **Consumer and action.** Who consumes this decision, and what action, explanation or audit record changes with each option? If a proposed head changes nothing, merge or omit it unless another legitimate consumer needs it.
2. **Observable evidence.** What reaches the consumer at the time of decision? Which sources are authoritative, current and complete for the scope? Name one fact that can settle the decision and one tempting fact that cannot. Never design around inaccessible information.
3. **Options and gaps.** Use the project's words. When an open-world three-way contract is useful, use support, refutation and insufficient evidence as distinct outcomes. An absent fact does not prove its opposite; an explicit negative can. If the evidence is clear but the contract gives no instruction, record the missing rule in the spec; do not silently label it as insufficient evidence. Record how conflicting evidence is handled, not just that it can occur.
4. **Dependency and precedence.** For each decision say whether it reads evidence directly or derives from other outputs. Write the exact precedence for incompatible findings and what remains visible even after the action is determined. Keep derived outputs visible when the consumer needs them; decide separately whether they require a learned head. Use a dependency table rather than a fixed number of heads.
5. **First falsifier.** Write one small family: an anchor, an admissible paraphrase, and a contrast that changes a decisive fact. Name the expected change and the invariant outputs. For an unresolved policy, show the smallest concrete pair that makes the decision ambiguous and ask the owner which action is intended. Do not start a battery to settle a missing policy.

Draft the answers from existing sources and mark each as confirmed, proposed or unresolved. Ask the owner only the unresolved choices that can change action, label, or evidence boundary. Continue on unaffected heads. Stop when the affected decisions have agreed boundaries and their first contrasts are explainable; any remaining gap must name which decision it blocks and who owns it.

## Put the result in the first spec or PR

Use one short row per decision: question; consumer and consequence; inputs and evidence authority; allowed options including missing, contradictory and unresolved evidence; dependencies and precedence; first contrast and invariants; open choice and owner if any. Link the private [design card](case-design.md) rather than expose reference vectors, lineage tags or grading keys in model input or a public PR. A spec and a reviewable family establish the intended behavior, not the student's measured capability; train and validate the student separately using independent families.

The open-world distinction is adapted from [ProofWriter](https://aclanthology.org/2021.findings-acl.317/). The intake, rule-gap handling and downstream-action questions are this skill's design adaptations, not capabilities demonstrated by that paper.
