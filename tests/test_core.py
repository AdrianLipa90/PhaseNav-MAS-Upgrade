from math import pi

from phasenav_mas.core import (
    ActionProposal,
    AgentState,
    IdentityState,
    MASRuntime,
    Verdict,
    circular_distance,
)


class StubAdapter:
    dimensions = 2

    def encode(self, text: str):
        base = float(len(text) % 6)
        return (base, base / 2.0)

    def distance(self, left, right):
        return circular_distance(left, right)


def initial_state():
    return AgentState(identity=IdentityState(agent_id="test-agent"))


def test_circular_distance_wraps_at_tau():
    assert circular_distance((0.01,), (2 * pi - 0.01,)) < 0.03


def test_perception_and_consolidation_are_audited():
    runtime = MASRuntime(StubAdapter())
    state = runtime.perceive(initial_state(), "novel observation")
    state = runtime.consolidate(state, threshold=0.5)
    assert len(state.working_memory) == 1
    assert len(state.long_term_memory) == 1
    assert state.audit_log[0].startswith("PERCEIVE:")
    assert state.audit_log[-1] == "CONSOLIDATE:1"


def test_consent_gate_denies_execution():
    calls = []
    runtime = MASRuntime(StubAdapter(), tools={"write": lambda args: calls.append(args)})
    proposal = ActionProposal(
        action_id="a1",
        tool="write",
        arguments={"value": 1},
        purpose="mutate external state",
        risk=0.2,
        requires_consent=True,
    )
    state, verdict, result = runtime.execute(initial_state(), proposal)
    assert verdict.verdict is Verdict.DENY
    assert result is None
    assert calls == []
    assert state.audit_log[-1].endswith("BLOCKED")


def test_registered_low_risk_tool_executes():
    runtime = MASRuntime(StubAdapter(), tools={"echo": lambda args: args["text"]})
    proposal = ActionProposal(
        action_id="a2",
        tool="echo",
        arguments={"text": "ok"},
        purpose="test",
    )
    state, verdict, result = runtime.execute(initial_state(), proposal)
    assert verdict.verdict is Verdict.ALLOW
    assert result == "ok"
    assert state.cycle == 1
