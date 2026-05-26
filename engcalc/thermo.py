"""Thermodynamics and heat-transfer estimates."""

from __future__ import annotations

import math


def ideal_gas_density(pressure_pa: float, temperature_k: float, molar_mass_kg: float = 0.029) -> float:
    r = 8.314
    return pressure_pa * molar_mass_kg / (r * temperature_k)


def conduction_heat_rate(
    k_w_mk: float, area_m2: float, delta_t_k: float, thickness_m: float
) -> float:
    return k_w_mk * area_m2 * delta_t_k / thickness_m


def convection_heat_rate(h_w_m2k: float, area_m2: float, delta_t_k: float) -> float:
    return h_w_m2k * area_m2 * delta_t_k


def lumped_capacitance_time_constant(
    density_kg_m3: float, cp_j_kgk: float, volume_m3: float, h_w_m2k: float, area_m2: float
) -> float:
    return density_kg_m3 * cp_j_kgk * volume_m3 / (h_w_m2k * area_m2)


def stefan_boltzmann_radiation(
    emissivity: float, area_m2: float, t_surface_k: float, t_ambient_k: float
) -> float:
    sigma = 5.670374419e-8
    return emissivity * sigma * area_m2 * (t_surface_k**4 - t_ambient_k**4)


def fin_efficiency_rect(m: float, length_m: float) -> float:
    """Rectangular fin efficiency (tip insulated approximation)."""
    if m * length_m < 1e-12:
        return 1.0
    return math.tanh(m * length_m) / (m * length_m)
