"""Engineering Calculator — Streamlit UI."""

from __future__ import annotations

import io
from datetime import datetime

import matplotlib.pyplot as plt
import streamlit as st

from engcalc import mechanics, orbital, thermo
from engcalc.materials import init_db, query_materials

st.set_page_config(page_title="Engineering Calculator", page_icon="⚙️", layout="wide")
st.title("Engineering Calculator")
st.caption(
    "Mechanics · thermodynamics · heat transfer · orbital estimates · materials DB · "
    "By [Aryan Tyagi](https://github.com/aryantyagi-prog)"
)

conn = init_db()
tab_mech, tab_thermo, tab_orbit, tab_mat = st.tabs(
    ["Mechanics", "Thermo & heat transfer", "Orbital", "Materials"]
)

with tab_mech:
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Torque")
        f_n = st.number_input("Force (N)", 0.0, 1e6, 150.0)
        lever = st.number_input("Lever arm (m)", 0.0, 100.0, 0.35)
        tq = mechanics.torque(f_n, lever)
        st.metric("Torque", f"{tq:.4f} N·m")

    with c2:
        st.subheader("Beam deflection")
        length = st.number_input("Span L (m)", 0.01, 50.0, 1.0)
        load = st.number_input("Point load (N)", 0.0, 1e6, 200.0)
        e_mod = st.number_input("Young's modulus E (GPa)", 1.0, 400.0, 69.0) * 1e9
        section = st.radio("Section", ["Rectangle", "Circle"], horizontal=True)
        if section == "Rectangle":
            b = st.number_input("Width b (m)", 0.001, 2.0, 0.02)
            h = st.number_input("Height h (m)", 0.001, 2.0, 0.04)
            i_val = mechanics.moment_of_inertia_rect(b, h)
        else:
            d = st.number_input("Diameter d (m)", 0.001, 2.0, 0.02)
            i_val = mechanics.moment_of_inertia_circle(d)

        support = st.selectbox("Support", ["Cantilever (tip load)", "Simply supported (center load)"])
        if support.startswith("Cantilever"):
            xs, ys = mechanics.cantilever_deflection_profile(load, length, e_mod, i_val)
            title = "Cantilever deflection"
        else:
            xs, ys = mechanics.simply_supported_center_load_profile(load, length, e_mod, i_val)
            title = "Simply supported deflection"
        max_d = float(ys.max())
        st.metric("Max deflection", f"{max_d:.3e} m")
        fig, ax = plt.subplots(figsize=(7, 2.8))
        ax.plot(xs, ys, color="#0066cc", lw=2)
        ax.set(xlabel="x (m)", ylabel="δ (m)", title=title)
        ax.grid(alpha=0.3)
        st.pyplot(fig)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")
        st.download_button("Download plot (PNG)", buf.getvalue(), "beam_deflection.png")

with tab_thermo:
    st.subheader("Heat transfer")
    col_a, col_b = st.columns(2)
    with col_a:
        k = st.number_input("Thermal conductivity k (W/m·K)", 0.01, 500.0, 50.0)
        area = st.number_input("Area (m²)", 0.0001, 100.0, 0.25)
        dt = st.number_input("ΔT (K)", 0.0, 2000.0, 50.0)
        thickness = st.number_input("Wall thickness (m)", 0.001, 10.0, 0.05)
        q_cond = thermo.conduction_heat_rate(k, area, dt, thickness)
        st.metric("Conduction Q", f"{q_cond:.2f} W")
        h = st.number_input("Convection h (W/m²·K)", 1.0, 500.0, 25.0)
        q_conv = thermo.convection_heat_rate(h, area, dt)
        st.metric("Convection Q", f"{q_conv:.2f} W")

    with col_b:
        emiss = st.slider("Emissivity ε", 0.0, 1.0, 0.85)
        t_surf = st.number_input("Surface T (K)", 100.0, 3000.0, 400.0)
        t_amb = st.number_input("Ambient T (K)", 100.0, 2000.0, 293.0)
        q_rad = thermo.stefan_boltzmann_radiation(emiss, area, t_surf, t_amb)
        st.metric("Radiation Q", f"{q_rad:.2f} W")
        rho = st.number_input("Density (kg/m³)", 100.0, 20000.0, 2700.0)
        cp = st.number_input("Specific heat (J/kg·K)", 100.0, 5000.0, 900.0)
        vol = st.number_input("Volume (m³)", 1e-6, 10.0, 0.001)
        tau = thermo.lumped_capacitance_time_constant(rho, cp, vol, h, area)
        st.metric("Lumped τ (s)", f"{tau:.2f}")

    st.subheader("Ideal gas (air)")
    p_pa = st.number_input("Pressure (Pa)", 1000.0, 1e7, 101325.0)
    t_k = st.number_input("Temperature (K)", 50.0, 2000.0, 293.0)
    rho_gas = thermo.ideal_gas_density(p_pa, t_k)
    st.metric("Density", f"{rho_gas:.4f} kg/m³")

with tab_orbit:
    alt = st.number_input("Circular orbit altitude (m)", 0.0, 500_000_000.0, 400_000.0, step=10_000.0)
    v = orbital.circular_orbit_velocity(alt)
    period = orbital.orbital_period(alt)
    st.metric("Circular velocity", f"{v:,.1f} m/s")
    st.metric("Orbital period", f"{period/3600:.2f} hours")
    st.subheader("Hohmann transfer Δv")
    alt2 = st.number_input("Target altitude (m)", 0.0, 500_000_000.0, 35_786_000.0, step=10_000.0)
    dv1, dv2 = orbital.hohmann_delta_v(alt, alt2)
    st.write(f"Burn 1: **{dv1:,.1f} m/s** · Burn 2: **{dv2:,.1f} m/s** · Total: **{dv1+dv2:,.1f} m/s**")

with tab_mat:
    min_e_gpa = st.number_input("Min E (GPa)", 0.0, 500.0, 0.0)
    max_rho = st.number_input("Max density (kg/m³)", 0.0, 25000.0, 10000.0)
    df = query_materials(
        conn,
        min_e=min_e_gpa * 1e9 if min_e_gpa > 0 else None,
        max_density=max_rho if max_rho > 0 else None,
    )
    st.dataframe(df, use_container_width=True)
    st.caption(f"Database refreshed {datetime.now():%Y-%m-%d %H:%M}")
