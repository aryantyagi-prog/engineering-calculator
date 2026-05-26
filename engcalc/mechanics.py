"""Solid mechanics helpers."""

from __future__ import annotations

import math

import numpy as np


def moment_of_inertia_rect(b: float, h: float) -> float:
    return b * h**3 / 12.0


def moment_of_inertia_circle(d: float) -> float:
    return math.pi * d**4 / 64.0


def torque(force_n: float, lever_m: float) -> float:
    return force_n * lever_m


def cantilever_deflection_profile(
    force_n: float, length_m: float, e_pa: float, i_m4: float, n: int = 300
) -> tuple[np.ndarray, np.ndarray]:
    x = np.linspace(0, length_m, n)
    y = (force_n * x**2 * (3 * length_m - x)) / (6 * e_pa * i_m4)
    return x, y


def simply_supported_center_load_profile(
    load_n: float, length_m: float, e_pa: float, i_m4: float, n: int = 300
) -> tuple[np.ndarray, np.ndarray]:
    x = np.linspace(0, length_m, n)
    y = np.zeros_like(x)
    for i, xi in enumerate(x):
        if xi <= length_m / 2:
            y[i] = (load_n * xi * (length_m**2 - xi**2)) / (16 * e_pa * i_m4)
        else:
            x2 = length_m - xi
            y[i] = (load_n * x2 * (length_m**2 - x2**2)) / (16 * e_pa * i_m4)
    return x, y
