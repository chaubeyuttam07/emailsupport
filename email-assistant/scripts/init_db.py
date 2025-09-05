# scripts/init_db.py
from src.database import Database

def main():
    print("Initializing DB...")
    Database()
    print("DB initialized at db/emails.db")

if __name__ == "__main__":
    main()
