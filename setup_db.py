import sqlite3
from pathlib import Path

db = Path("users.db")
if db.exists():
    db.unlink()

conn = sqlite3.connect("users.db")
c = conn.cursor()
c.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")
# Example user: username=BOODY password=ABDALLAH123
c.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("BOODY", "ABDALLAH123"))
conn.commit()
conn.close()
print("Database created with user: BOODY / ABDALLAH123")