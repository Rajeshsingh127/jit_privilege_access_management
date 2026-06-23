"""Quick check that DATABASE_URL in .env reaches PostgreSQL."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import text

from app.db.session import SessionLocal, engine
from app.db.base import Base
from app.models.users import User


def main() -> None:
    with engine.connect() as conn:
        version = conn.execute(text("SELECT version()")).scalar()
        print("Engine OK:", (version or "")[:80])

    db = SessionLocal()
    try:
        one = db.execute(text("SELECT 1")).scalar()
        print("Session OK: SELECT 1 =>", one)
    finally:
        db.close()


###test metadata alembic 
def test_metadata_alembic():
    print(Base.metadata.tables.keys())

if __name__ == "__main__":
    test_metadata_alembic()