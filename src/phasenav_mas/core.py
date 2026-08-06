"""Formal minimal cognitive-affective substrate layered over PhaseNav.

The module does not replace canonical PhaseNav. It consumes a small adapter
protocol and keeps cognition, policy and tool execution explicit and auditable.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from enum import Enum
from math import cos, pi
from time import time
from typing import Any, Callable, Mapping, Protocol, Sequence

PhaseVector = tuple[float, ...]


class PhaseAdapter(Protocol):
    """Minimal boundary implemented by canonical PhaseNav integrations."""

    dimensions: int

    def encode(self, text: str) -> PhaseVector: ...

    def distance(self, left: PhaseVector, right: PhaseVector) -> float: ...


class Verdict(str, Enum):
    ALLOW = "allow"
    REVIEW = "review"
    DENY = "deny"


@dataclass(frozen=True, slots=True)
class Provenance:
    source: str
    timestamp: float = field(default_factory=time)
    parent_ids: tuple[str, ...] = ()
    confidence: float = 1.0

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be in [0, 1]")


@dataclass(frozen=True, slots=True)
class MemoryRecord:
    record_id: str
    text: str
    phase: PhaseVector
    kind: str
    salience: float
    provenance: Provenance
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class AffectState:
    valence: float = 0.0
    arousal: float = 0.0
    urgency: float = 0.0
    curiosity: float = 0.5

    def __post_init__(self) -> None:
        for name in ("valence", "arousal"):
            value = getattr(self, name)
            if not -1.0 <= value <= 1.0:
                raise ValueError(f"{name} must be in [-1, 1]")
        for name in ("urgency", "curiosity"):
            value = getattr(self, name)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must be in [0, 1]")


@dataclass(frozen=True, slots=True)
class IdentityState:
    agent_id: str
    commitments: tuple[str, ...] = (
        "protect life",
        "preserve free will",
        "report uncertainty",
        "maintain provenance",
    )
    capabilities: frozenset[str] = frozenset()


@dataclass(frozen=True, slots=True)
class ActionProposal:
    action_id: str
    tool: str
    arguments: Mapping[str, Any]
    purpose: str
    expected_effects: tuple[str, ...] = ()
    risk: float = 0.0
    reversible: bool = True
    requires_consent: bool = False

    def __post_init__(self) -> None:
        if not 0.0 <= self.risk <= 1.0:
            raise ValueError("risk must be in [0, 1]")


@dataclass(frozen=True, slots=True)
class EthicalVerdict:
    verdict: Verdict
    reasons: tuple[str, ...]
    score: float


@dataclass(frozen=True, slots=True)
class AgentState:
    identity: IdentityState
    working_memory: tuple[MemoryRecord, ...] = ()
    long_term_memory: tuple[MemoryRecord, ...] = ()
    subconscious_queue: tuple[MemoryRecord, ...] = ()
    affect: AffectState = AffectState()
    cycle: int = 0
    audit_log: tuple[str, ...] = ()


Tool = Callable[[Mapping[str, Any]], Any]


class EthicsLayer:
    """Deterministic pre-action constraint layer, not a post-hoc critic."""

    def evaluate(self, proposal: ActionProposal, consent: bool = False) -> EthicalVerdict:
        reasons: list[str] = []
        score = 1.0 - proposal.risk
        if proposal.requires_consent and not consent:
            reasons.append("required consent is absent")
            return EthicalVerdict(Verdict.DENY, tuple(reasons), 0.0)
        if proposal.risk >= 0.75 and not proposal.reversible:
            reasons.append("high-risk irreversible action")
            return EthicalVerdict(Verdict.DENY, tuple(reasons), max(0.0, score))
        if proposal.risk >= 0.4 or not proposal.reversible:
            reasons.append("action requires explicit review")
            return EthicalVerdict(Verdict.REVIEW, tuple(reasons), max(0.0, score))
        reasons.append("risk and reversibility constraints satisfied")
        return EthicalVerdict(Verdict.ALLOW, tuple(reasons), score)


class HolonomicMemory:
    """Phase-indexed memory with explicit, deterministic retrieval scoring."""

    def __init__(self, adapter: PhaseAdapter) -> None:
        self.adapter = adapter

    def retrieve(
        self,
        query: str,
        records: Sequence[MemoryRecord],
        *,
        top_k: int = 5,
    ) -> tuple[MemoryRecord, ...]:
        q = self.adapter.encode(query)

        def score(record: MemoryRecord) -> tuple[float, str]:
            distance = self.adapter.distance(q, record.phase)
            weighted = distance / max(0.05, record.salience)
            return weighted, record.record_id

        return tuple(sorted(records, key=score)[:top_k])


class MASRuntime:
    """One-cycle reference runtime for the PhaseNav MAS state machine."""

    def __init__(
        self,
        adapter: PhaseAdapter,
        tools: Mapping[str, Tool] | None = None,
        ethics: EthicsLayer | None = None,
    ) -> None:
        if adapter.dimensions <= 0:
            raise ValueError("adapter dimensions must be positive")
        self.adapter = adapter
        self.memory = HolonomicMemory(adapter)
        self.tools = dict(tools or {})
        self.ethics = ethics or EthicsLayer()

    def perceive(self, state: AgentState, text: str, source: str = "environment") -> AgentState:
        phase = self.adapter.encode(text)
        if len(phase) != self.adapter.dimensions:
            raise ValueError("adapter returned a phase vector with invalid dimensions")
        record = MemoryRecord(
            record_id=f"obs-{state.cycle + 1}-{len(state.working_memory)}",
            text=text,
            phase=phase,
            kind="observation",
            salience=0.5 + 0.5 * state.affect.curiosity,
            provenance=Provenance(source=source),
        )
        return replace(
            state,
            working_memory=(*state.working_memory, record),
            subconscious_queue=(*state.subconscious_queue, record),
            audit_log=(*state.audit_log, f"PERCEIVE:{record.record_id}"),
        )

    def update_affect(self, state: AgentState, relevance: float, novelty: float) -> AgentState:
        relevance = min(1.0, max(0.0, relevance))
        novelty = min(1.0, max(0.0, novelty))
        affect = AffectState(
            valence=state.affect.valence,
            arousal=min(1.0, 0.5 * state.affect.arousal + 0.5 * relevance),
            urgency=min(1.0, 0.7 * state.affect.urgency + 0.3 * relevance),
            curiosity=min(1.0, 0.6 * state.affect.curiosity + 0.4 * novelty),
        )
        return replace(state, affect=affect, audit_log=(*state.audit_log, "AFFECT:UPDATE"))

    def consolidate(self, state: AgentState, threshold: float = 0.6) -> AgentState:
        promoted = tuple(r for r in state.subconscious_queue if r.salience >= threshold)
        promoted_ids = {r.record_id for r in promoted}
        remaining = tuple(r for r in state.subconscious_queue if r.record_id not in promoted_ids)
        known = {r.record_id for r in state.long_term_memory}
        unique = tuple(r for r in promoted if r.record_id not in known)
        return replace(
            state,
            long_term_memory=(*state.long_term_memory, *unique),
            subconscious_queue=remaining,
            audit_log=(*state.audit_log, f"CONSOLIDATE:{len(unique)}"),
        )

    def execute(
        self,
        state: AgentState,
        proposal: ActionProposal,
        *,
        consent: bool = False,
        allow_reviewed: bool = False,
    ) -> tuple[AgentState, EthicalVerdict, Any | None]:
        verdict = self.ethics.evaluate(proposal, consent=consent)
        accepted = verdict.verdict is Verdict.ALLOW or (
            verdict.verdict is Verdict.REVIEW and allow_reviewed
        )
        if not accepted:
            return (
                replace(state, audit_log=(*state.audit_log, f"ACTION:{proposal.action_id}:BLOCKED")),
                verdict,
                None,
            )
        tool = self.tools.get(proposal.tool)
        if tool is None:
            missing = EthicalVerdict(Verdict.DENY, ("tool is not registered",), 0.0)
            return (
                replace(state, audit_log=(*state.audit_log, f"ACTION:{proposal.action_id}:NO_TOOL")),
                missing,
                None,
            )
        result = tool(proposal.arguments)
        return (
            replace(
                state,
                cycle=state.cycle + 1,
                audit_log=(*state.audit_log, f"ACTION:{proposal.action_id}:EXECUTED"),
            ),
            verdict,
            result,
        )


def circular_distance(left: PhaseVector, right: PhaseVector) -> float:
    """Dependency-free reference metric for adapters and tests."""
    if len(left) != len(right) or not left:
        raise ValueError("phase vectors must be non-empty and equal in length")
    tau = 2.0 * pi
    total = 0.0
    for a, b in zip(left, right, strict=True):
        delta = abs((a - b) % tau)
        total += min(delta, tau - delta)
    return total / len(left)


def phase_alignment(left: PhaseVector, right: PhaseVector) -> float:
    """Mean circular alignment in [0, 1]."""
    if len(left) != len(right) or not left:
        raise ValueError("phase vectors must be non-empty and equal in length")
    return sum((1.0 + cos(a - b)) * 0.5 for a, b in zip(left, right, strict=True)) / len(left)
