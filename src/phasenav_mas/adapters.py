"""Adapters for integrating the optional MAS layer with canonical PhaseNav."""

from __future__ import annotations

from typing import Any

from .core import PhaseVector, circular_distance


class CanonicalPhaseNavAdapter:
    """Thin adapter over the public canonical PhaseNav encoding API.

    Import is delayed so ``phasenav-mas`` remains installable without PhaseNav.
    """

    dimensions = 36

    def __init__(self) -> None:
        try:
            from ciel_geometry.phasenav import M_sentence_phase
        except ImportError as exc:
            raise RuntimeError(
                "Canonical PhaseNav is not installed. Install the 'phasenav' extra "
                "or provide a custom PhaseAdapter."
            ) from exc
        self._encode: Any = M_sentence_phase

    def encode(self, text: str) -> PhaseVector:
        vector = tuple(float(value) for value in self._encode(text))
        if len(vector) != self.dimensions:
            raise ValueError(f"canonical PhaseNav returned {len(vector)} dimensions")
        return vector

    def distance(self, left: PhaseVector, right: PhaseVector) -> float:
        return circular_distance(left, right)
