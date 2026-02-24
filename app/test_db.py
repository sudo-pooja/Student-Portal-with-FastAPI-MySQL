from database import SessionLocal
from sqlalchemy import text

def test_connection():
    db = None
    try:
        db = SessionLocal()
        result = db.execute(text("SELECT 1"))
        print("Database connected successfully:", result.fetchone())
    except Exception as e:
        print("Database connection failed:", e)
    finally:
        if db is not None:
            db.close()

if __name__ == "__main__":
    test_connection()
