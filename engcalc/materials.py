"""SQLite materials database."""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

DEFAULT_DB = Path(__file__).resolve().parent.parent / "data" / "materials.db"

SEED = [
    ("Aluminum 6061", 69e9, 2700, 276e6, 2.5),
    ("Steel A36", 200e9, 7850, 250e6, 0.8),
    ("Titanium Ti-6Al-4V", 114e9, 4420, 880e6, 35.0),
    ("Inconel 718", 200e9, 8190, 1034e6, 45.0),
    ("PLA (3D print)", 3.5e9, 1250, 60e6, 1.8),
    ("Lunar regolith simulant (bulk)", 1.5e9, 1800, 0.5e6, 0.0),
]


def init_db(path: Path = DEFAULT_DB) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS materials (
            name TEXT PRIMARY KEY,
            E REAL,
            density REAL,
            yield_strength REAL,
            cost_per_kg REAL
        )"""
    )
    for row in SEED:
        try:
            conn.execute(
                "INSERT INTO materials VALUES (?, ?, ?, ?, ?)", row
            )
        except sqlite3.IntegrityError:
            pass
    conn.commit()
    return conn


def query_materials(
    conn: sqlite3.Connection,
    min_e: float | None = None,
    max_density: float | None = None,
    min_yield: float | None = None,
) -> pd.DataFrame:
    q = "SELECT name, E, density, yield_strength, cost_per_kg FROM materials WHERE 1=1"
    params: list[float] = []
    if min_e is not None:
        q += " AND E >= ?"
        params.append(min_e)
    if max_density is not None:
        q += " AND density <= ?"
        params.append(max_density)
    if min_yield is not None:
        q += " AND yield_strength >= ?"
        params.append(min_yield)
    rows = conn.execute(q, params).fetchall()
    return pd.DataFrame(
        rows,
        columns=["name", "E (Pa)", "density (kg/m³)", "yield (Pa)", "cost ($/kg)"],
    )
