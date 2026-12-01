"""Euler-Maruyama stepping for the dimensionless overdamped SDE."""

from __future__ import annotations

import random
from typing import Sequence

from .model import Vector, drift
from .noise import coordinate_increment


def step(
    state: Sequence[float],
    *,
    geometry: str,
    flux: float,
    drive: float,
    temperature: float,
    dt: float,
    rng: random.Random,
) -> Vector:
    """Take one Euler-Maruyama step in quotient coordinates."""
    if dt <= 0:
        raise ValueError("dt must be positive")
    if len(state) != 3:
        raise ValueError("quotient state must have length 3")
    velocity = drift(state, geometry, flux, drive)
    noise = coordinate_increment(rng, temperature, dt)
    return tuple(state[i] + velocity[i] * dt + noise[i] for i in range(3))
