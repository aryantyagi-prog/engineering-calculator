"""Orbital mechanics quick estimates."""

from __future__ import annotations

import math

MU_EARTH = 3.986004418e14  # m^3/s^2
R_EARTH = 6_371_000.0


def circular_orbit_velocity(altitude_m: float) -> float:
    r = R_EARTH + altitude_m
    return math.sqrt(MU_EARTH / r)


def orbital_period(altitude_m: float) -> float:
    r = R_EARTH + altitude_m
    return 2 * math.pi * math.sqrt(r**3 / MU_EARTH)


def hohmann_delta_v(altitude_from_m: float, altitude_to_m: float) -> tuple[float, float]:
    r1 = R_EARTH + altitude_from_m
    r2 = R_EARTH + altitude_to_m
    v1 = math.sqrt(MU_EARTH / r1)
    v2 = math.sqrt(MU_EARTH / r2)
    a_transfer = (r1 + r2) / 2
    v_peri = math.sqrt(MU_EARTH * (2 / r1 - 1 / a_transfer))
    v_apo = math.sqrt(MU_EARTH * (2 / r2 - 1 / a_transfer))
    return abs(v_peri - v1), abs(v2 - v_apo)
