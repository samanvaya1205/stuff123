# Step 2 — User Registration

Implement the `POST /register` handler so new users can create an account and be logged in immediately.

## What already exists

- `GET /register` renders `templates/register.html` (done)
- The form POSTs `name`, `email`, `password` to `/register`
- `register.html` displays `{{ error }}` when passed from the route
- `users` table: `id`, `name`, `email` (UNIQUE), `password_hash`, `created_at`
- `get_db()` in `database/db.py` returns a connection with row factory + FK enforcement

## What to implement

Add `methods=["GET", "POST"]` to the `/register` route and handle the POST branch.

### Happy path

1. Read `name`, `email`, `password` from `request.form`
2. Hash the password with `werkzeug.security.generate_password_hash`
3. Insert the new user into `users`
4. Store `user_id` and `name` in the session
5. Redirect to `/expenses` (the dashboard, coming in a later step — redirect to `/` for now)

### Validation & error cases

| Condition | Error message |
|-----------|--------------|
| Any field is blank | "All fields are required." |
| Password shorter than 8 characters | "Password must be at least 8 characters." |
| Email already registered (`IntegrityError`) | "An account with that email already exists." |

On error, re-render `register.html` passing `error=<message>` so the template displays it.

### Session key

```python
session["user_id"] = <new user's id>
session["user_name"] = <name>
```

## Prerequisites

`app.secret_key` must be set before sessions work. Add this line near the top of `app.py` before running:

```python
app.secret_key = "dev-secret-change-in-production"
```

## Imports needed

```python
from flask import request, session, redirect, url_for
from werkzeug.security import generate_password_hash
from sqlite3 import IntegrityError
from database.db import get_db
```

## Acceptance criteria

- Submitting a valid form creates a row in `users` and redirects away from `/register`
- Submitting a duplicate email stays on `/register` and shows the duplicate-email error
- Submitting a blank form stays on `/register` and shows the required-fields error
- Short password stays on `/register` and shows the password-length error
- Passwords are stored hashed, never as plain text
