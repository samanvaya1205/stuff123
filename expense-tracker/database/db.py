import sqlite3
import os
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(__file__), "spendly.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            name          TEXT    NOT NULL,
            email         TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL,
            created_at    TEXT    NOT NULL DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS expenses (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            title      TEXT    NOT NULL,
            amount     REAL    NOT NULL,
            category   TEXT    NOT NULL,
            date       TEXT    NOT NULL,
            created_at TEXT    NOT NULL DEFAULT (datetime('now'))
        );
    """)
    conn.commit()
    conn.close()


def seed_db():
    conn = get_db()

    conn.execute(
        "INSERT OR IGNORE INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Arjun Sharma", "arjun@example.com", generate_password_hash("password123")),
    )
    conn.commit()

    user = conn.execute(
        "SELECT id FROM users WHERE email = ?", ("arjun@example.com",)
    ).fetchone()

    sample_expenses = [
        (user["id"], "Groceries",        1850.00, "Food",          "2026-04-28"),
        (user["id"], "Metro card recharge", 500.00, "Transport",   "2026-04-27"),
        (user["id"], "Netflix",           649.00,  "Entertainment", "2026-04-25"),
        (user["id"], "Electricity bill", 2100.00,  "Utilities",    "2026-04-20"),
        (user["id"], "Lunch with team",   720.00,  "Food",         "2026-04-18"),
    ]

    conn.executemany(
        "INSERT INTO expenses (user_id, title, amount, category, date) VALUES (?, ?, ?, ?, ?)",
        sample_expenses,
    )
    conn.commit()
    conn.close()

    print("Seeded: arjun@example.com / password123")
