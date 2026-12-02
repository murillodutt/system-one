# Grafo System One Engineer

Use this mode when a System 1 investigation has multiple hypotheses, reader or runtime routes, or successive case compositions, and returning to the work should not require rereading the whole history. The output is a project-local dependency map and the next executable proof, not a new benchmark, approval, runtime, or autonomous dispatch system. Keep a simple case family on the ordinary workflow.

## Build the smallest useful graph

1. **Start from the consumer decision.** Record the observed failure and direction, the exact contract and baseline, and the acceptance condition. Point to the source; do not copy cases or private memory. Distinguish a measured model decision from readiness or another downstream decision derived by a policy.
2. **Attach the evidence.** For each consequential claim, record the observed fact, or mark it proposed or unresolved. Attach the smallest durable source locator plus the version or digest, scope, date, result, and what changes would invalidate it. A matching digest establishes identity, not validity or authorization.
3. **Separate lanes.** Keep case and family provenance, label/reference, reader capability, transport capture, and scoring as different nodes. Compare sibling cases only after their lineage is checked. Record approval as its own scoped dependency: person or role, data, destination, condition and expiration if relevant. One lane passing neither qualifies nor authorizes another.
4. **Work one ready edge.** Trace prerequisites backwards from the requested outcome. Show the current blocker and nearest two or three relevant neighbors, including contradictory evidence or a superseding decision. Reuse accepted results for unchanged inputs and scope. Test only the changed link; if nothing executable is ready, name the blocking dependency and decision needed. Search the map again on resumption, rather than restarting at its first node.
5. **Close from evidence.** Record the observed result, denominators, original receipt, scope of the claim, and what remains unresolved. Keep historical scores immutable. An adaptive repair or replacement score is diagnostic; independent improvement needs untouched, lineage-separated families.

## Use stable nodes and directed edges

Use any project-owned format that can keep stable IDs and source locators. A small table is enough. Use the smallest relevant subset of these node kinds: objective, case family, decision, hypothesis, proof, approval, artifact, attempt, and score. Use `requires` for an obligation, `measured_by` for an observation, `supports` or `refutes` for evidence, `derived_from` for lineage, and `supersedes` for a newer decision or artifact. Record edge direction explicitly. A chronological link or nearby node is not evidence of cause. Reject cycles in `requires` edges; if an iterative experiment appears cyclic, create a new version of the artifact or hypothesis instead of overwriting the original.

| Node | State | Required record |
|---|---|---|
| Goal or decision | Proposed, ready, blocked, complete | Consumer outcome and scope-specific criterion |
| Proof or attempt | Not run, passed, failed, effect uncertain | Pinned inputs and rules, first output or terminal evidence, limits |
| Approval | Pending, granted with conditions, expired, revoked | Exact scope and authority; never include secrets |
| Artifact or score | Draft, sealed, superseded | Version or digest, source locator and dependencies |

Readers receive only their allowed packet. Keep graph branches that reveal answer keys, candidate predictions, origin IDs, intended changes, sibling relationships or other readers' votes under custody, not in the packet. Starting from a graph lookup does not widen read or write access.

## Worked example: a new composition with retained cases

Suppose a frozen evaluation uses (r) retained and (n) new cases. The score `S` requires a sealed reference `R` and a first capture `C`; `C` requires `R` and the frozen composition `M`. `R` requires two independent sealed readings `A` and `B` plus source-based resolution of meaningful disagreements and rule gaps. `B` requires both reader competence and a permitted transport. Endpoint authorization is separate from the proof that the endpoint actually served the pinned model.

- A fictitious run can pass shape, capture and restart tests while the same reader fails on semantic judgments. Record the first result as transport evidence, not admission. If a provider route cannot establish the required one-submission property, preserve the uncertain effect and do not resend; test only the changed route or qualify a different permitted reader. One client turn does not itself prove one provider submission.
- When the predicted downstream action is wrong but the grant agrees, cross-tabulate it against the prerequisite judgment and replay the pinned composition rule *on the saved labels*. This can locate which input accounts for the discrepancy under that rule without proving that the candidate reference is correct or that the model understood the fact. Do not rerun inference merely to make that cross-tabulation.
- Once the reference is sealed, evaluate the whole composition in one first execution. Report retained, selected-after-observation and genuinely new strata separately, even if a project combines them for its diagnostic score. Store the complete-vector count, decision counts, critical direction errors, reference status, and lineage. Never select replacement cases or edit target labels after seeing that execution to improve its reported score.

For case authorship, resume [case design](case-design.md). For packet isolation, metrics, and split auditing use [review and measurement](review-and-measurement.md). The consuming project supplies its own gates, test inputs and publication rules.
