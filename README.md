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

**Part 1: Setup**
- Import modules from SQLAlchemy:
  - `from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean`
  - `from sqlalchemy.ext.declarative import declarative_base`
  - `from sqlalchemy.orm import sessionmaker, relationship`
- Create engine and session:
  - `engine = create_engine('sqlite:///shop.db')`
  - `Base = declarative_base()`
  - `Session = sessionmaker(bind=engine)`
  - `session = Session()`

**Part 2: Define Tables (models)**
- `User` table: `id` (PK), `name` (string), `email` (string, unique)
- `Product` table: `id` (PK), `name` (string), `price` (integer)
- `Order` table: `id` (PK), `user_id` (FK → `users.id`), `product_id` (FK → `products.id`), `quantity` (integer)
- Relationships:
  - A `User` can have many `Order` rows (`relationship('Order', back_populates='user')`).
  - A `Product` can appear in many `Order` rows (`relationship('Order', back_populates='product')`).

**Part 3: Create Tables**
- Use `Base.metadata.create_all(engine)` to create tables. Note: if you change models during development, either delete `shop.db` or drop/recreate tables in code.

**Part 4: Insert Data**
- Add at least 2 users, 3 products, and 4 orders using `session.add()` and `session.commit()`.
- The assignment `main.py` includes helper functions to `get_or_create` and `create_order` to avoid duplicates.

**Part 5: Queries**
- Retrieve and print all users.
- Retrieve and print all products (name and price).
- Retrieve and print all orders showing the user's name, product name, and quantity.
- Update a product's price and `session.commit()` the change.
- Delete a user by ID and commit.

**Part 6: Bonus (Optional)**
- `Order` includes `status` (Boolean) to represent shipped or not.
- Query orders where `status == False`.
- Count orders per user (e.g., `len(user.orders)` when relationships are loaded).

**Run the script**

From the project folder (with the virtualenv activated):

```bash
python main.py
```

**Notes**
- If you modify table definitions (add/remove columns) while `shop.db` already exists, SQLite won't alter existing tables. Either delete `shop.db` or update the script to drop and recreate tables during development.
- The provided `main.py` is written in SQLAlchemy 2.x style (typed declarative or classic `Column` usage depending on implementation). Adjust imports if you refactor to fully-typed models (use `typing` and `Mapped`, `mapped_column`).