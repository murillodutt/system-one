# system-one

Plugin for Claude Code and Codex that designs, authors and validates case families, reference labels and evaluation plans for compact System 1 decision models. It works without network access: the skill, its references and an offline split auditor are inside the package.

- Skill: [skills/system-one-engineering/SKILL.md](skills/system-one-engineering/SKILL.md), invoked with `/system-one:system-one-engineering` in Claude Code and `$system-one-engineering` in Codex.
- Authoring pipeline: [Graph-based case authoring](skills/system-one-engineering/references/graph-authoring.md) takes a root request through expansion and Best-of-N selection to a training lot for distillation.
- Evidence map: [Grafo System One Engineer](skills/system-one-engineering/references/evidence-graph.md) is one table of claims that names the next observation able to change the decision.
- Repair mode: [Case transplant](skills/system-one-engineering/references/case-transplant.md) preserves the baseline while testing a replacement cohort.
- Auditor: `python3 skills/system-one-engineering/scripts/audit_splits.py --help`.
- Changes by version: [RELEASES.md](RELEASES.md).

Installation, after adding the catalog with `claude plugin marketplace add murillodutt/system-one` or `codex plugin marketplace add murillodutt/system-one`:

```sh
claude plugin install system-one@system-one-catalog
```

```sh
codex plugin add system-one@system-one-catalog
```

Details, project profiles and use without the plugin are in the [catalog README](../README.md).

Released under the [MIT License](LICENSE).
