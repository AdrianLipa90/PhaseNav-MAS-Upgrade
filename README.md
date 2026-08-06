# PhaseNav MAS Upgrade
## Minimal Cognitive-Affective Agent Substrate

PhaseNav MAS is an **optional, non-invasive upgrade layer** for canonical PhaseNav. It adds explicit agent state, tiered memory, affective control variables, ethical preconditions, tool/MCP execution and auditable consolidation without copying or modifying the canonical PhaseNav implementation.

## Architectural invariant

```text
canonical PhaseNav
  encode / circular geometry / trajectory / holonomy / retrieval
                    ↓ adapter
PhaseNav MAS
  perception → attention/memory → affect → reasoning/planning
             → ethics → MCP/tools → reflection → consolidation
```

Installing or importing `phasenav_mas` does not require PhaseNav. Canonical integration is loaded only when `CanonicalPhaseNavAdapter` is instantiated.

## State model

The formal agent state is

```text
Σ(t) = (Identity, Percept, Affect, WorkingMemory, LongTermMemory,
        SubconsciousQueue, Ethics, Reasoning, ExecutionBoundary, AuditTrace)
```

The subconscious layer is a bounded background queue, not a hidden authority. Its outputs remain provenance-bearing hypotheses until explicit consolidation.

See [`docs/FORMALISM.md`](docs/FORMALISM.md) for definitions and falsifiable invariants.

## Current v0.1 modules

- PhaseNav adapter protocol and delayed canonical adapter
- circular phase-vector metric
- provenance-bearing observations
- working, long-term and subconscious memory tiers
- deterministic holonomic retrieval reference
- affect vector: valence, arousal, urgency and curiosity
- pre-action ethics verdicts: `ALLOW`, `REVIEW`, `DENY`
- registered tool/MCP execution boundary
- append-only runtime audit trace
- memory consolidation

## Installation

Standalone substrate:

```bash
pip install -e .
```

With canonical PhaseNav integration:

```bash
pip install -e ".[phasenav]"
```

Development:

```bash
pip install -e ".[dev]"
pytest -q
```

## Minimal use

```python
from phasenav_mas.adapters import CanonicalPhaseNavAdapter
from phasenav_mas import AgentState, IdentityState, MASRuntime

runtime = MASRuntime(CanonicalPhaseNavAdapter())
state = AgentState(identity=IdentityState(agent_id="agent-01"))
state = runtime.perceive(state, "Inspect the current task and preserve provenance")
state = runtime.consolidate(state)
```

Custom backends implement only:

```python
class PhaseAdapter:
    dimensions: int
    def encode(self, text: str) -> tuple[float, ...]: ...
    def distance(self, left, right) -> float: ...
```

## Ethics and execution

Every external action is first represented as an `ActionProposal` containing the tool, arguments, purpose, expected effects, risk, reversibility and consent requirement. The runtime never invokes an unregistered tool and does not execute a denied proposal.

## Repository relation

- Canonical source: `AdrianLipa90/noema-phasenav-core`
- Upgrade source: this repository
- Integration direction: MAS depends optionally on PhaseNav; PhaseNav does not depend on MAS.

## Status

`v0.1` reference implementation on `feat/formalize-mas-v0.1`. The branch is intentionally separate from `main` pending CI and review.

Copyright © 2026 Adrian Lipa. Commercial licensing is available separately from the research license.
