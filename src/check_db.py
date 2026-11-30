import os
import psycopg
from dotenv import load_dotenv
load_dotenv()

def main():
    user = os.getenv("DB_USER")
    if not user or user == "YOUR_MACOS_USERNAME":
        raise SystemExit("Set DB_USER in .env to your local PostgreSQL role.")
    try:
        with psycopg.connect(
            host=os.getenv("DB_HOST","localhost"),
            port=os.getenv("DB_PORT","5432"),
            dbname=os.getenv("DB_NAME","soc_lab"),
            user=user,
            password=os.getenv("DB_PASSWORD") or None,
        ) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT COUNT(*) FROM security_events")
                print(f"Connected. Security events loaded: {cur.fetchone()[0]}")
    except psycopg.Error as exc:
        raise SystemExit(f"Connection failed: {exc}")

if __name__ == "__main__":
    main()
