# Engineering Calculator

Multi-domain **Python engineering toolkit** with a Streamlit UI — mechanics, thermodynamics, heat transfer, orbital quick-estimates, and a materials database.

By [Aryan Tyagi](https://github.com/aryantyagi-prog).

## Quick start

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Modules

| Module | Examples |
|--------|----------|
| `engcalc/mechanics.py` | Torque, beam deflection (cantilever & simply supported), section inertia |
| `engcalc/thermo.py` | Conduction, convection, radiation, lumped capacitance, ideal gas density |
| `engcalc/orbital.py` | Circular orbit v/T, Hohmann Δv |
| `engcalc/materials.py` | SQLite materials DB with filter queries |

## Resume pitch

> Built a Streamlit engineering calculator covering structural deflection, heat-transfer estimates, and orbital mechanics — the same domains I use in ME coursework and NASA payload work.

## License

MIT
