"""PhaseNav MAS optional cognitive-affective and execution-control upgrade."""

from .canonical import BackendManifest, CanonicalPhaseNavAdapter, PhaseState
from .crystal import CrystalManifest, LoadedCrystal, load_crystal, load_manifest, write_manifest
from .ethics import (
    ActionProposal,
    AuthorisationReceipt,
    Authoriser,
    ConstraintStatus,
    EthicalContext,
    EthicalPolicy,
    EthicalVerdict,
    EthicalVerdictCode,
)
from .kernel import MASCognitiveKernel, MASGenerationResult
from .memory import (
    AppendOnlyMemoryLedger,
    ConsolidationDecision,
    ConsolidationPolicy,
    MemoryCandidate,
    MemoryConsolidator,
    PersistentMemoryController,
    TransactionalHolonomicMemory,
)
from .mcp import (
    CapabilityGrant,
    MCPExecutionRequest,
    MCPExecutionResult,
    MCPInduction,
    MCPRegistry,
    MCPRouter,
    MCPState,
    MCPToolBinding,
    MCPToolManifest,
)
from .profiles import (
    CrystalProfile,
    EncoderProfile,
    LEGACY_TEXT_36D,
    PRECISE_TEXT_36D,
    RepresentationProfile,
)
from .provenance import ProvenanceRecord
from .receipts import ReplayReceipt
from .runtime import ExternalDependency, SystemRuntimeManifest, build_runtime_manifest

__version__ = "0.1.0.dev0"

__all__ = [
    "ActionProposal",
    "AppendOnlyMemoryLedger",
    "AuthorisationReceipt",
    "Authoriser",
    "BackendManifest",
    "CanonicalPhaseNavAdapter",
    "CapabilityGrant",
    "ConsolidationDecision",
    "ConsolidationPolicy",
    "ConstraintStatus",
    "CrystalManifest",
    "CrystalProfile",
    "EncoderProfile",
    "EthicalContext",
    "EthicalPolicy",
    "EthicalVerdict",
    "EthicalVerdictCode",
    "ExternalDependency",
    "LEGACY_TEXT_36D",
    "LoadedCrystal",
    "MASCognitiveKernel",
    "MASGenerationResult",
    "MCPExecutionRequest",
    "MCPExecutionResult",
    "MCPInduction",
    "MCPRegistry",
    "MCPRouter",
    "MCPState",
    "MCPToolBinding",
    "MCPToolManifest",
    "MemoryCandidate",
    "MemoryConsolidator",
    "PRECISE_TEXT_36D",
    "PersistentMemoryController",
    "PhaseState",
    "ProvenanceRecord",
    "ReplayReceipt",
    "RepresentationProfile",
    "SystemRuntimeManifest",
    "TransactionalHolonomicMemory",
    "build_runtime_manifest",
    "load_crystal",
    "load_manifest",
    "write_manifest",
]
