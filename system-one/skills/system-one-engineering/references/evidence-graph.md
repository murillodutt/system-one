# Grafo System One Engineer

Use this map when a System 1 investigation has several hypotheses or stages, and resuming it should not mean rereading its history or rerunning what was already shown. It is one project-local table that answers one question: which observation, run next, can change the decision? It is not a benchmark, an approval record or a runtime. A simple case family stays on the ordinary workflow.

## Keep one table of claims

Write one row for each claim the requested outcome depends on. Start from the consumer decision and trace its prerequisites backwards.

| Column | Content |
|---|---|
| Claim | One statement that can be true or false, such as "the reference for family F is settled" |
| Requires | The claims that must hold before this one can be tested |
| Status | Open, shown, refuted, or blocked with the missing input named. A row becomes shown only when the observation that could refute it ran at the claim's full scope and did not; a partial check or an incomplete run leaves it open |
| Evidence | Where the observation is kept, its version or digest, its scope and its denominators |
| Refuter | The cheapest observation that would prove the claim wrong |

Keep different kinds of claim in different rows: case and family lineage, label or reference, reader capability, transport, and score. One row passing does not show another. A run that returns well-formed output shows that transport worked, not that the reader judged correctly; a matching digest shows identity, not validity. A permission the project has not granted is the missing input of a blocked row; the project's own record of it stays with the project.

## Work one ready row

1. **Pick.** Among the open rows whose requirements are all shown, take the one with the cheapest refuter, and run it.
2. **Record.** Write the observed result and its scope in the row. Earlier results and historical scores stay as they were.
3. **Reuse.** A shown row holds while its inputs and scope are unchanged. When something changes, reopen only the rows that require the changed one.
4. **Version.** A refuted claim gets a new row for the revised hypothesis; do not overwrite the old one. If two rows seem to require each other, a version is missing.
5. **Stop.** When no row is ready, name the blocking input and who decides it. On resumption, read the table, not the history.

Rows that reveal answer keys, predictions, origin IDs, intended changes, sibling relationships or other readers' votes stay in custody and out of any reader packet. A score obtained after an adaptive repair or replacement is diagnostic; independent improvement needs untouched, lineage-separated families.

## Worked example: a new composition with retained cases

A frozen evaluation mixes retained and new cases. The outcome "score S is valid" requires "reference R is settled" and "first capture C is complete". R requires two independent readings and a source-based resolution of their meaningful disagreements. One of those readings requires "reader B judges this contract competently" and "the route to B returns complete, well-formed output".

- A fictitious run passes shape and capture tests while reader B fails semantic judgments. The route row becomes shown and the competence row refuted. The next ready row is a different qualified reader, not a second run of the same transport test.
- The predicted downstream action is wrong although a prerequisite judgment agrees with the reference. The cheapest refuter is offline: cross-tabulate the action against the prerequisite and replay the pinned composition rule on the saved labels. That locates which input accounts for the discrepancy under that rule, with no new inference, and without proving that the reference is correct.
- Once R is shown, evaluate the whole composition in one first execution. Report retained, selected-after-observation and new strata separately, with complete-vector counts and critical direction errors. Do not select replacement cases or edit target labels after seeing that execution.

For case authorship, resume [case design](case-design.md). For packet isolation, metrics and split auditing, use [review and measurement](review-and-measurement.md).
