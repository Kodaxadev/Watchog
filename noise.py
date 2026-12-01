"""Thermal noise on the three-dimensional global-phase quotient."""

from __future__ import annotations

import math
import random
from typing import Sequence

from .model import Q, Vector


def coordinate_increment(
    rng: random.Random, temperature: float, dt: float
) -> Vector:
    """Draw dimensionless quotient noise with covariance 2*temperature*dt*I."""
    if temperature < 0 or dt < 0:
        raise ValueError("temperature and dt must be nonnegative")
    scale = math.sqrt(2.0 * temperature * dt)
    return tuple(scale * rng.gauss(0.0, 1.0) for _ in range(3))


def phase_increment(
    rng: random.Random, temperature: float, dt: float
) -> Vector:
    """Draw node phase noise with covariance 2*temperature*dt*P."""
    dx = coordinate_increment(rng, temperature, dt)
    return tuple(sum(Q[i][j] * dx[j] for j in range(3)) for i in range(4))
