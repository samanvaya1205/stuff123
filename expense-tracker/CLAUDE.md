# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** is a Flask-based personal expense tracking web app targeted at Indian users (rupee currency). It's structured as a step-by-step learning project — routes in `app.py` are marked with implementation step numbers, and several handlers are placeholders awaiting implementation.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Initialize and seed the database (run once before starting)
python -c "from database.db import init_db, seed_db; init_db(); seed_db()"

# Run the development server (http://localhost:5001)
python app.py

# Run tests
pytest
pytest -v  # verbose
```

## Architecture

### Stack
- **Backend**: Flask 3.1.3 + Jinja2 templates
- **Database**: SQLite via `sqlite3` stdlib (no ORM, no migration tool)
- **Auth**: Werkzeug PBKDF2 password hashing
- **Frontend**: Custom CSS (no framework), vanilla JS, Google Fonts (DM Serif Display / DM Sans)

### Key Files

- **`app.py`** — Application entry point; all route definitions live here. Routes marked `# Step N` are student-implementation placeholders.
- **`database/db.py`** — Three functions: `get_db()` (new connection per call, row factory + foreign keys enabled), `init_db()` (CREATE TABLE IF NOT EXISTS), `seed_db()` (INSERT OR IGNORE test data).
- **`templates/base.html`** — Master layout: sticky navbar, footer, Google Fonts, JS includes.
- **`static/css/style.css`** — Global component styles (buttons, forms, navbar/footer). CSS variables for the color system (`--accent`, `--accent-2`, `--paper`, `--ink`).
- **`static/css/landing.css`** — Landing-page-only styles (hero, browser mockup, modal).

### Database Schema

```
users: id, name, email (UNIQUE), password_hash, created_at
expenses: id, user_id (FK → users, CASCADE), title, amount, category, date, created_at
```

Database file is at `database/spendly.db` (relative to `db.py`). No `SECRET_KEY` is set yet — sessions will need one before auth can be implemented.

### Seed Credentials

Test user seeded by `seed_db()`: `arjun@example.com` / `password123`

### What's Implemented vs. Placeholder

**Done**: Landing page, login/register form templates, terms/privacy pages, DB schema + seed, CSS design system, video modal (inline JS in `landing.html`).

**Placeholder routes** (GET-only shells, no POST handlers yet): `/logout`, `/profile`, `/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`.

**Not started**: POST handlers for `/login` and `/register`, session management, all expense CRUD logic, tests.
