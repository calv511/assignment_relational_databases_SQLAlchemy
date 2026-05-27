# Relational Database with SQLAlchemy (Assignment)

**Objective:**
Practice creating and managing a relational database using Python and SQLAlchemy. Define tables, set up relationships, and perform basic CRUD operations.

**Prerequisites:**
- Python 3.8+
- A virtual environment (recommended)
- Install SQLAlchemy:

```bash
python -m pip install SQLAlchemy
```

**Database:**
- Uses SQLite for simplicity: `sqlite:///shop.db`

**Files:**
- `main.py` — the Python script implementing the assignment (models, CRUD, queries).

**Run the script**

From the project folder (with the virtualenv activated):

```bash
python main.py
```

**Notes**
- If you modify table definitions (add/remove columns) while `shop.db` already exists, SQLite won't alter existing tables. Either delete `shop.db` or update the script to drop and recreate tables during development.