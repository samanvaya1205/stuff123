# Step 3 — Login & Logout

Implement the `POST /login` handler so returning users can sign in, and the `GET /logout` handler so they can sign out.

## What already exists

- `GET /login` renders `templates/login.html` (done)
- The form POSTs `email` and `password` to `/login`
- `login.html` displays `{{ error }}` when passed from the route
- `users` table: `id`, `name`, `email` (UNIQUE), `password_hash`, `created_at`
- `get_db()` in `database/db.py` returns a connection with row factory + FK enforcement
- `app.secret_key` is already set
- Session keys established in Step 2: `session["user_id"]`, `session["user_name"]`

## What to implement

### POST /login

Add `methods=["GET", "POST"]` to the `/login` route and handle the POST branch.

#### Happy path

1. Read `email` and `password` from `request.form`
2. Look up the user row by email: `SELECT * FROM users WHERE email = ?`
3. Verify the password with `werkzeug.security.check_password_hash(user["password_hash"], password)`
4. Store `user_id` and `user_name` in the session
5. Redirect to `/` (dashboard redirect will be updated in a later step)

#### Validation & error cases

| Condition | Error message |
|-----------|--------------|
| Either field is blank | "All fields are required." |
| No user found for that email, or password doesn't match | "Invalid email or password." |

On error, re-render `login.html` passing `error=<message>`.

Use the **same generic message** for both "user not found" and "wrong password" — this avoids leaking which emails are registered.

#### Session keys

```python
session["user_id"]   = user["id"]
session["user_name"] = user["name"]
```

### GET /logout

Replace the placeholder in `/logout` with a real handler:

1. Call `session.clear()` to remove all session data
2. Redirect to `url_for("landing")`

## Imports needed

```python
from werkzeug.security import check_password_hash   # add alongside generate_password_hash
```

Everything else (`request`, `session`, `redirect`, `url_for`, `get_db`) is already imported.

## Acceptance criteria

- Submitting valid credentials stores `user_id` / `user_name` in the session and redirects away from `/login`
- Submitting a wrong password stays on `/login` and shows "Invalid email or password."
- Submitting an unregistered email stays on `/login` and shows "Invalid email or password."
- Submitting a blank form stays on `/login` and shows "All fields are required."
- Visiting `/logout` clears the session and redirects to the landing page
- After logout, the session no longer contains `user_id`
