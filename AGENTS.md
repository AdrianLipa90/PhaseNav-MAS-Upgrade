# Agent Entry Point

All automated and human-assisted work in this repository is governed by the
[`AGENTS/`](AGENTS/) directory.

Before changing any file, read:

1. `AGENTS/README.md`
2. `AGENTS/policies/stage-gate.yaml`
3. `AGENTS/policies/language-separation.yaml`
4. `AGENTS/workflows/default-action.yaml`
5. `AGENTS/workflows/end-of-action.yaml`

The repository-wide rule is: every completed action must update the relevant
LaTeX sources, append provenance, rebuild the root-level PDF, and generate a
validation receipt. A Git commit is forbidden until Stage 6 and requires
explicit user authorisation.
