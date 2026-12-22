import sqlite3
from pathlib import Path

PASTA = Path(__file__).parent


def conectar(caminho=PASTA / "loja.db"):
    con = sqlite3.connect(caminho)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript((PASTA / "schema.sql").read_text(encoding="utf-8"))
    return con
