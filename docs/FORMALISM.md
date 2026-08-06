# PhaseNav MAS Formalism v0.1

## 1. Scope

PhaseNav MAS is an optional cognitive-affective control layer over canonical PhaseNav. It does not redefine PhaseNav encoding, trajectory, holonomy, retrieval or phase-gate mathematics. It consumes those capabilities through an adapter boundary and adds agent state, memory tiers, affective modulation, ethical constraints, action execution and consolidation.

## 2. Agent state

The complete state at cycle `t` is

\[
\Sigma_t = (I_t, P_t, A_t, W_t, L_t, U_t, E_t, R_t, X_t, \Lambda_t)
\]

where:

- `I_t` — identity and persistent commitments,
- `P_t` — current percept encoded in `T^D`, canonically `D = 36`,
- `A_t` — attention and affect state,
- `W_t` — bounded working memory,
- `L_t` — long-term holonomic memory,
- `U_t` — subconscious/background consolidation queue,
- `E_t` — ethical policy state,
- `R_t` — reasoning/planning state,
- `X_t` — registered tool and MCP execution boundary,
- `Λ_t` — append-only provenance and audit trace.

A phase vector is

\[
\phi = (\phi_1,\ldots,\phi_D) \in \mathbb{T}^D,\qquad \phi_i\in[0,2\pi).
\]

MAS never treats a hash fingerprint as a phase representation. Composition and distance must remain circular.

## 3. Transition

One cognitive cycle is a deterministic state transition

\[
\Sigma_{t+1}=F(\Sigma_t,o_t,c_t),
\]

with observation `o_t` and explicit execution context `c_t`. The reference ordering is:

\[
\text{perceive}\to\text{attend}\to\text{retrieve}\to\text{affect}\to
\text{reason}\to\text{plan}\to\text{ethics}\to\text{execute}\to
\text{reflect}\to\text{consolidate}.
\]

No tool call may bypass the ethics transition. No memory write may omit provenance.

## 4. Memory

Each record is

\[
m=(id,text,\phi,k,s,p,\mu),
\]

where `k` is memory kind, `s` salience, `p` provenance and `μ` metadata.

Working memory `W_t` stores active records. Long-term memory `L_t` stores consolidated records. The subconscious queue `U_t` is not a hidden authority: it is a bounded background-processing queue whose outputs remain hypotheses until promoted with provenance.

Reference retrieval ranks records by

\[
r(q,m)=\frac{d_{\mathbb{T}^D}(q,\phi_m)}{\max(\epsilon,s_m)}.
\]

A canonical adapter may replace this ranking with PhaseNav's Berry-corrected `M_score`, provided the replacement is explicit and testable.

## 5. Affect

Affect is a control vector, not an assertion of phenomenal consciousness:

\[
a_t=(v_t,\alpha_t,u_t,c_t),
\]

where `v` is valence, `α` arousal, `u` urgency and `c` curiosity. Affect modulates attention, salience and planning priority. It never overrides ethical constraints or provenance requirements.

## 6. Ethics

For proposed action

\[
x=(tool,args,purpose,effects,risk,reversible,consent),
\]

the ethics layer returns

\[
\mathcal{E}(x)=(verdict,reasons,score),
\]

where `verdict ∈ {ALLOW, REVIEW, DENY}`. The reference policy denies absent required consent and high-risk irreversible actions, and requires review for moderate risk or irreversibility.

Ethics is a precondition of execution:

\[
Execute(x)\iff \mathcal{E}(x)=ALLOW
\]

or an explicitly reviewed `REVIEW` verdict. `DENY` cannot be overridden by the ordinary runtime path.

## 7. MCP/tool boundary

MCP is represented as a registry of named capabilities. The planner may only emit proposals against registered tools. Arguments, purpose, expected effects and reversibility must be represented before invocation. Results are appended to the audit trace and may enter memory only through a provenance-bearing record.

## 8. Optional-upgrade invariant

The package must satisfy:

1. canonical PhaseNav remains independently installable and usable;
2. importing `phasenav_mas` does not import PhaseNav;
3. canonical PhaseNav is loaded only by `CanonicalPhaseNavAdapter`;
4. custom adapters may implement alternative PhaseNav-compatible backends;
5. no canonical source file is copied or modified by this repository;
6. all integration failures are explicit, never silently replaced with unrelated hashing.

## 9. Falsifiable minimum

Version 0.1 is considered minimally functional when tests demonstrate:

- circular phase distance across the `0/2π` boundary;
- deterministic perception and memory promotion;
- consent-gated denial;
- review for irreversible actions;
- successful registered-tool execution;
- explicit failure when canonical PhaseNav is unavailable.
