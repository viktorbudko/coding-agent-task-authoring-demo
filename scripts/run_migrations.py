from app.database import connect, run_migrations


if __name__ == "__main__":
    conn = connect()
    try:
        run_migrations(conn)
    finally:
        conn.close()
