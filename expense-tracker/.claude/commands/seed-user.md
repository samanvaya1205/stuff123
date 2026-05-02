Seed the development SQLite database with a test user and sample expenses.

Run this from the project root (expense-tracker/expense-tracker):

```bash
python -c "from database.db import init_db, seed_db; init_db(); seed_db()"
```

This will:
1. Create the `database/spendly.db` file if it doesn't exist
2. Run `CREATE TABLE IF NOT EXISTS` for `users` and `expenses`
3. Insert a seed user:
   - **Email:** arjun@example.com
   - **Password:** password123
4. Insert 5 sample expenses for that user

If the database already contains the seed user the script is safe to re-run (INSERT OR IGNORE).
