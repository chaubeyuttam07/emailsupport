# src/database.py
import sqlite3
import os
import json

class Database:
    def __init__(self, db_path="db/emails.db"):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.create_tables()

    def create_tables(self):
        cur = self.conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS emails (
                        id TEXT PRIMARY KEY,
                        sender TEXT,
                        subject TEXT,
                        body TEXT,
                        date TEXT,
                        sentiment TEXT,
                        priority_label TEXT,
                        priority_score REAL,
                        extracted TEXT,
                        summary TEXT,
                        draft TEXT,
                        status TEXT)''')
        self.conn.commit()

    def save_email(self, email, processed, draft):
        cur = self.conn.cursor()
        cur.execute('''INSERT OR REPLACE INTO emails
                       (id, sender, subject, body, date, sentiment, priority_label, priority_score, extracted, summary, draft, status)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                    (email["id"], email["sender"], email["subject"], email["body"], email.get("date", ""),
                     processed.get("sentiment"), processed.get("priority_label"), processed.get("priority_score"),
                     json.dumps(processed.get("extracted")), processed.get("summary"), draft, "Pending"))
        self.conn.commit()

    def list_emails(self, limit=100):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM emails ORDER BY priority_score DESC, date DESC LIMIT ?", (limit,))
        rows = cur.fetchall()
        return rows
