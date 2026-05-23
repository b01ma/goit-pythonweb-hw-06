# goit-pythonweb-hw-06

## What is implemented

- SQLAlchemy models for groups, students, teachers, subjects, and grades
- Alembic migration scaffold with initial schema migration
- `seed.py` for filling the database with random data via Faker
- `my_select.py` with 10 required select queries

## Setup

1. Create `.env` from `.env.example` and set your PostgreSQL password.
2. Make sure the Docker container with PostgreSQL is running on port `5432`.
3. Install dependencies if needed:

```bash
pip install -r requirements.txt
```

## Run migrations

```bash
.venv/bin/python -m alembic upgrade head
```

## Seed database

```bash
.venv/bin/python seed.py
```

## Query examples

```python
from my_select import select_1, select_2

print(select_1())
print(select_2(1))
```