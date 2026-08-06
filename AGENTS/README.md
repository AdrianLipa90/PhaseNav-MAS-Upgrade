# AGENTS Workspace

This directory is the operational control plane for every human or automated
agent working on PhaseNav MAS Upgrade. It is deliberately a directory rather
than a single instruction file because the workflow requires persistent state,
validated schemas, receipts, quarantine, reusable templates, and executable
checks.

## Mandatory reading order

1. `policies/language-separation.yaml`
2. `policies/stage-gate.yaml`
3. `policies/provenance.yaml`
4. `policies/commit-policy.yaml`
5. `workflows/default-action.yaml`
6. `workflows/end-of-action.yaml`
7. `state/CURRENT_STAGE.yaml`

## Non-negotiable rules

- Repository documentation, code, schemas, tests, receipts, and agent
  instructions are written in English.
- Scientific manuscript material is written in Polish and must remain separate
  from technical documentation.
- No implementation is treated as validated without a recorded test oracle and
  receipt.
- Every action ends by updating relevant LaTeX sources and rebuilding
  `PhaseNav_MAS_Instruction_Manual.pdf` in the repository root.
- Provenance is append-only.
- No commit is permitted before Stage 6.
- Stage 6 still requires explicit user authorisation.
- Agents may not silently widen scope, capabilities, or authority.

## Directory roles

- `policies/` - normative repository rules.
- `workflows/` - ordered operational procedures.
- `schemas/` - machine-checkable record formats.
- `templates/` - starting records for actions, receipts, and handoffs.
- `scripts/` - deterministic workflow utilities.
- `state/` - current stage and append-only provenance state.
- `receipts/` - generated validation receipts.
- `quarantine/` - untrusted or unresolved artefacts awaiting review.
- `stage2/` - canonical inspection evidence and oracle reports.
- `stage3/` - improvement implementation and correction reports.
- `stage4/` - repeated functional, adversarial, packaging, and recovery evidence.
- `stage5/` - independent confirmation evidence and release-gate findings.
