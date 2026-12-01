"""Four-junction Watchog model in dimensionless quotient coordinates."""

from __future__ import annotations

import math
from typing import Sequence

Vector = tuple[float, ...]

# Orthonormal columns; Q.T @ 1 = 0 and Q.T @ Q = I_3.
Q: tuple[Vector, ...] = (
    (1 / math.sqrt(2), 1 / math.sqrt(6), 1 / math.sqrt(12)),
    (-1 / math.sqrt(2), 1 / math.sqrt(6), 1 / math.sqrt(12)),
    (0.0, -2 / math.sqrt(6), 1 / math.sqrt(12)),
    (0.0, 0.0, -3 / math.sqrt(12)),
)

GEOMETRIES: dict[str, Vector] = {
    "opposite": (0.5, 1.0, 0.5, 1.0),
    "adjacent": (0.5, 0.5, 1.0, 1.0),
}


def node_phases(x: Sequence[float]) -> Vector:
    """Map three orthonormal quotient coordinates to four zero-mean phases."""
    if len(x) != 3:
        raise ValueError("quotient state must have length 3")
    return tuple(sum(Q[i][j] * x[j] for j in range(3)) for i in range(4))


def quotient_coordinates(theta: Sequence[float]) -> Vector:
    """Project any node phases onto the common-phase-free coordinates."""
    if len(theta) != 4:
        raise ValueError("node phase vector must have length 4")
    return tuple(sum(Q[i][j] * theta[i] for i in range(4)) for j in range(3))


def vector_potential(flux: float) -> Vector:
    """Frozen node-4 reference gauge: all external phase is on bond 1."""
    return (flux, 0.0, 0.0, 0.0)


def bond_phases(theta: Sequence[float], flux: float) -> Vector:
    if len(theta) != 4:
        raise ValueError("node phase vector must have length 4")
    a = vector_potential(flux)
    return tuple(theta[(i + 1) % 4] - theta[i] - a[i] for i in range(4))


def energy(x: Sequence[float], geometry: str, flux: float) -> float:
    """Josephson energy divided by E_J."""
    try:
        strengths = GEOMETRIES[geometry]
    except KeyError as exc:
        raise ValueError(f"unknown geometry: {geometry}") from exc
    theta = node_phases(x)
    return -sum(ej * math.cos(phi) for ej, phi in zip(strengths, bond_phases(theta, flux)))


def gradient_theta(x: Sequence[float], geometry: str, flux: float) -> Vector:
    """Return grad(U)/E_J in node coordinates (before quotient projection)."""
    try:
        strengths = GEOMETRIES[geometry]
    except KeyError as exc:
        raise ValueError(f"unknown geometry: {geometry}") from exc
    phases = bond_phases(node_phases(x), flux)
    currents = tuple(ej * math.sin(phi) for ej, phi in zip(strengths, phases))
    return tuple(currents[(i - 1) % 4] - currents[i] for i in range(4))


def drift(x: Sequence[float], geometry: str, flux: float, drive: float) -> Vector:
    """Dimensionless quotient drift Q.T @ (-grad(U) + I_ext) / E_J."""
    grad = gradient_theta(x, geometry, flux)
    injection = (drive, 0.0, -drive, 0.0)
    node_force = tuple(injection[i] - grad[i] for i in range(4))
    return tuple(sum(Q[i][j] * node_force[i] for i in range(4)) for j in range(3))


def winding_number(x: Sequence[float], flux: float, tolerance: float = 1e-9) -> int:
    """Return integer winding label using principal arguments in (-pi, pi]."""
    phases = bond_phases(node_phases(x), flux)
    principal = []
    for phase in phases:
        value = math.atan2(math.sin(phase), math.cos(phase))
        if value <= -math.pi:
            value = math.pi
        principal.append(value)
    raw = (flux + sum(principal)) / (2 * math.pi)
    nearest = round(raw)
    if abs(raw - nearest) > tolerance:
        raise ArithmeticError(f"winding label is not integer-valued: {raw}")
    return int(nearest)
