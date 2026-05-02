# Step 1 — Database Setup

Create `database/db.py` — the module that every other step depends on. It exposes three functions: `get_db()`, `init_db()`, and `seed_db()`.

## What already exists

- `database/` directory with an empty `__init__.py`
- `database/db.py` file (empty — you write it from scratch)
- `app.py` already imports `get_db` from `database.db` — don't change that import

## What to implement

### 1. Module-level constants

```python
import sqlite3
import os
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(__file__), "spendly.db")
```

Use `os.path.dirname(__file__)` so the `.db` file always lands in the `database/` folder regardless of where you launch the server from.

---

### 2. `get_db()`

Open and return a SQLite connection. Two settings are required:

| Setting | Why |
|---------|-----|
| `conn.row_factory = sqlite3.Row` | Lets callers access columns by name: `row["email"]` instead of `row[1]` |
| `PRAGMA foreign_keys = ON` | SQLite disables FK enforcement by default — this turns it on per connection |

Callers are responsible for closing the connection (use `try/finally` in route handlers).

---

### 3. `init_db()`

Create both tables using `executescript`. Use `CREATE TABLE IF NOT EXISTS` so the function is safe to re-run.

**`users` table**

| Column | Type | Constraints |
|--------|------|-------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `name` | TEXT | NOT NULL |
| `email` | TEXT | NOT NULL UNIQUE |
| `password_hash` | TEXT | NOT NULL |
| `created_at` | TEXT | NOT NULL DEFAULT (datetime('now')) |

**`expenses` table**

| Column | Type | Constraints |
|--------|------|-------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `user_id` | INTEGER | NOT NULL, REFERENCES users(id) ON DELETE CASCADE |
| `title` | TEXT | NOT NULL |
| `amount` | REAL | NOT NULL |
| `category` | TEXT | NOT NULL |
| `date` | TEXT | NOT NULL |
| `created_at` | TEXT | NOT NULL DEFAULT (datetime('now')) |

`ON DELETE CASCADE` means deleting a user automatically deletes all their expenses.

---

### 4. `seed_db()`

Insert one test user and five sample expenses so you have data to work with immediately.

**Test user:** `arjun@example.com` / `password123`

Use `INSERT OR IGNORE` for the user so re-running seed doesn't crash on the UNIQUE constraint.

After inserting the user, fetch their `id` and link all five expenses to it via `executemany`.

Sample expenses (title, amount, category, date):

| Title | Amount | Category | Date |
|-------|--------|----------|------|
| Groceries | 1850.00 | Food | 2026-04-28 |
| Metro card recharge | 500.00 | Transport | 2026-04-27 |
| Netflix | 649.00 | Entertainment | 2026-04-25 |
| Electricity bill | 2100.00 | Utilities | 2026-04-20 |
| Lunch with team | 720.00 | Food | 2026-04-18 |

Print `"Seeded: arjun@example.com / password123"` at the end so you know it ran.

---

## Running it

```bash
python -c "from database.db import init_db, seed_db; init_db(); seed_db()"
```

Run this once before starting the server.

---

## Definition of done

- [ ] `database/db.py` can be imported without errors
- [ ] `get_db()` returns a `sqlite3.Connection`
- [ ] Rows returned by queries are accessible by column name (`row["email"]`)
- [ ] Foreign key enforcement is enabled on every connection
- [ ] `init_db()` creates the `users` table with all required columns
- [ ] `init_db()` creates the `expenses` table with all required columns
- [ ] `init_db()` is safe to run multiple times without error
- [ ] Deleting a user automatically deletes their expenses (CASCADE)
- [ ] `seed_db()` inserts the test user `arjun@example.com`
- [ ] The seeded password is stored as a hash, not plain text
- [ ] `seed_db()` inserts five sample expenses linked to the test user
- [ ] Running `seed_db()` twice does not raise an error
- [ ] `database/spendly.db` is created on disk after running `init_db()`
- [ ] Running the one-liner command prints `Seeded: arjun@example.com / password123`
