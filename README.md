# System One — plugin for Claude Code and Codex

<img src="system-one/assets/diagram.webp" alt="Grafo System One: the authoring pipeline from a root request through graph expansion and Best-of-N selection to distillation">

Independent plugin for engineering the cases that teach and test compact System 1 decision models: models that read a state and return one discrete choice per decision. It turns an observed decision failure into a design card, a case family with minimal contrasts and invariance controls, an independent label review, a training lot and a measurement plan with regression checks. Before anything is written, an intake settles who authors each part and with which model, interviewing the owner only on what the incoming context leaves ambiguous, absent or poorly explained: the author of the cases, with their label proposals and weights, does not write the decision heads. Three independent readers then read each label blind, and their agreement with the proposal admits it with full or reduced weight or sends the case to adjudication. Everything the skill uses is inside the package; it does not access the network or require another plugin.

Changes by version: [RELEASES.md](system-one/RELEASES.md).

| Plugin | When to use | Skill |
| --- | --- | --- |
| `system-one` | Author, audit and measure cases and labels for a System 1 decision model | [system-one-engineering](system-one/skills/system-one-engineering/SKILL.md) |

## What the package contains

```
.                                              catalog (marketplace), the root of the public repository
├── .claude-plugin/marketplace.json            read by Claude Code and Codex
├── LICENSE · README.md
└── system-one/                                the plugin
    ├── .claude-plugin/plugin.json             Claude manifest
    ├── .codex-plugin/plugin.json              Codex manifest (logo and icon)
    ├── assets/logo.png · logo.svg             logo
    ├── assets/diagram.webp                    pipeline diagram shown in this README
    ├── LICENSE · README.md · RELEASES.md
    └── skills/system-one-engineering/         one skill for both hosts
        ├── SKILL.md
        ├── agents/openai.yaml                 Codex interface and implicit invocation
        ├── assets/logo.svg
        ├── references/decision-intake.md      step 0: authorship and boundaries
        ├── references/case-design.md · execution-grounded-cases.md
        ├── references/qualify-authoring.md · review-and-measurement.md
        ├── references/evidence-graph.md · graph-authoring.md · case-transplant.md
        └── scripts/audit_splits.py            offline split auditor (Python 3.9+, no dependencies)
```

## Use in Claude Code

Add the public catalog and install the plugin:

```sh
claude plugin marketplace add murillodutt/system-one
```

```sh
claude plugin install system-one@system-one-catalog --scope user
```

To try it in one session without installing, clone the catalog and pass the plugin folder:

```sh
claude --plugin-dir /absolute/path/to/catalog/system-one
```

Invoke it with `/system-one:system-one-engineering`, or let the model choose the skill from its description (observed decision failures, out-of-fold error analysis, minimal pairs, label audits, blind label review, targeted improvement).

## Use in Codex

```sh
codex plugin marketplace add murillodutt/system-one
```

```sh
codex plugin add system-one@system-one-catalog
```

Both hosts also accept the path of a local copy of the catalog in place of `murillodutt/system-one`. Another public plugin is also named `system-one`, so install this one by its full identifier, `system-one@system-one-catalog`.

In a new session, select the skill with `$system-one-engineering`. Codex runs the cached copy (`~/.codex/plugins/cache/system-one-catalog/system-one/<version>/`); after changing the source, update the plugin through the host before using the new version.

## Use without the plugin

The folder `system-one/skills/system-one-engineering` works on its own. Copy it to `~/.claude/skills/system-one-engineering` (Claude Code) or `~/.codex/skills/system-one-engineering` (Codex). The split auditor also runs directly:

```sh
python3 system-one/skills/system-one-engineering/scripts/audit_splits.py manifest.jsonl
```

The manifest is private JSONL with exactly the fields `id`, `partition`, `source_id`, `source_family` and `state_sha256`, one row per case; it needs no labels or raw states. The auditor reports duplicate IDs and any source, family or state shared across partitions. Exit code 0 means no exact overlap, 1 overlap, and 2 an invalid or unreadable manifest.

To pick the best of several formulations of a case and carry the winners to a training lot, use [graph-based case authoring](system-one/skills/system-one-engineering/references/graph-authoring.md). To resume a multi-stage investigation without repeating accepted checks, use the separate [evidence map](system-one/skills/system-one-engineering/references/evidence-graph.md).

To test a targeted repair by replacing a cohort, use [case transplant](system-one/skills/system-one-engineering/references/case-transplant.md). The method preserves the original baseline and separates the composition test from proof that the model improved.

## Project profiles

The skill holds the method; each project holds its own facts. When a project uses the skill for its own model, it names a System 1 profile in its agent instructions (`AGENTS.md` or `CLAUDE.md`), for example: "When using system-one-engineering, read docs/research/my-model-profile.md first." A useful profile states:

- the canonical decision contract and how to check its pinned version;
- what the model reads, and therefore which contrasts it can see;
- the answer options of each decision and how the consumer turns them into action;
- the authorship record of the step 0 intake: who writes the heads, who writes the cases with their label proposals and weights, who the three readers and the teacher are, what a head is in the project, and how a label weight reaches training with its full and reduced values;
- which data authors may see and which stays out of authoring and training;
- the project's own gates for readers, training and promotion.

Without a profile, the skill takes labels, decisions and gates from the project's contract and does not assume them.

## Limits

- The skill does not authorize reader dispatch, external data sharing, training or promotion; those stay with the project's own rules.
- The skill requires different authors for the heads and for the cases, and three readers that are neither author's model, and provides none of them: each is a person, or a model the project is authorized to call, preferably from another vendor.
- The plugin installs no hooks: the auditor runs when the skill or you call it.
- Behavior changes of the skill are qualified by blind comparisons against the previous version, not by the structural checks of `claude plugin validate`.

## License

Released under the [MIT License](LICENSE). The sources that the references cite are citations; the package bundles none of their code.
