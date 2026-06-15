import sqlite3

DB_NAME = "chat_history.db"

def init_db():
    """Create the table if it doesn't exist."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT,
            content TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_message(role, content):
    """Save a user or assistant message to the database."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO messages (role, content) VALUES (?, ?)", (role, content))
    conn.commit()
    conn.close()

def get_chat_history(limit=10):
    """Retrieve the last 'n' messages for context."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # Get the latest messages in descending order, then reverse them
    cursor.execute("SELECT role, content FROM messages ORDER BY id DESC LIMIT ?", (limit,))
    history = cursor.fetchall()
    conn.close()
    return [{"role": h[0], "parts": [h[1]]} for h in reversed(history)]