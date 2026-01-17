import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = "Oasis.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # 1. Tasks
    c.execute('''CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        category TEXT,
        status TEXT,
        due_date DATE,
        priority TEXT
    )''')
    
    # 2. Daily Habit Logs (Tracking if you did it today)
    c.execute('''CREATE TABLE IF NOT EXISTS habits (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        habit_name TEXT,
        status BOOLEAN,
        date DATE,
        UNIQUE(habit_name, date)
    )''')

    # 3. Habit List (Your custom list of habits)
    c.execute('''CREATE TABLE IF NOT EXISTS habit_types (
        habit_name TEXT PRIMARY KEY
    )''')

    # 4. Media
    c.execute('''CREATE TABLE IF NOT EXISTS media (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        type TEXT,
        rating INTEGER,
        notes TEXT,
        date_finished DATE,
        image_url TEXT 
    )''')
    
    # Insert default habits if list is empty
    c.execute('SELECT count(*) FROM habit_types')
    if c.fetchone()[0] == 0:
        defaults = [("🧘 Meditate",), ("🏃‍♀️ Walk",), ("💧 Water",), ("📖 Read",)]
        c.executemany('INSERT INTO habit_types VALUES (?)', defaults)

    conn.commit()
    conn.close()

# --- TASKS ---
def add_task(task, category, status, due_date, priority):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('INSERT INTO tasks (task, category, status, due_date, priority) VALUES (?, ?, ?, ?, ?)', 
              (task, category, status, due_date, priority))
    conn.commit()
    conn.close()

def get_tasks():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM tasks", conn)
    conn.close()
    return df

def update_task_status(task_id, new_status):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('UPDATE tasks SET status = ? WHERE id = ?', (new_status, task_id))
    conn.commit()
    conn.close()

# --- HABIT MANAGEMENT (NEW) ---
def get_habit_list():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT habit_name FROM habit_types')
    # Returns a simple list like ['Run', 'Read']
    return [row[0] for row in c.fetchall()]

def add_new_habit_type(habit_name):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        c.execute('INSERT INTO habit_types (habit_name) VALUES (?)', (habit_name,))
        conn.commit()
    except:
        pass # Ignore duplicates
    conn.close()

def delete_habit_type(habit_name):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('DELETE FROM habit_types WHERE habit_name = ?', (habit_name,))
    conn.commit()
    conn.close()

# --- DAILY LOGGING ---
def add_habit_log(habit_name, status, date):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        c.execute('INSERT OR REPLACE INTO habits (habit_name, status, date) VALUES (?, ?, ?)', 
                  (habit_name, status, date))
        conn.commit()
    except:
        pass
    conn.close()

def get_daily_habits(date):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT habit_name, status FROM habits WHERE date = ?', (date,))
    rows = c.fetchall()
    conn.close()
    return {row[0]: row[1] for row in rows}

# --- MEDIA ---
def add_media_log(title, type, rating, notes, date_finished, image_url):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('INSERT INTO media (title, type, rating, notes, date_finished, image_url) VALUES (?, ?, ?, ?, ?, ?)', 
              (title, type, rating, notes, date_finished, image_url))
    conn.commit()
    conn.close()

def get_media_logs():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM media ORDER BY date_finished DESC", conn)
    conn.close()
    return df