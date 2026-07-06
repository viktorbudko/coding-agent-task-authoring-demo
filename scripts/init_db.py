from app.database import connect, run_migrations
from app.config import get_settings


def main() -> None:
    settings = get_settings()
    conn = connect(settings.db_path)
    try:
        run_migrations(conn)
        print(f"Initialized database at {settings.db_path}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
