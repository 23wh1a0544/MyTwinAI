import sqlite3
import os

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect("data/timetable.db")
cursor = conn.cursor()

# USERS
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

# CLASSES
cursor.execute("""
CREATE TABLE IF NOT EXISTS classes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    subject TEXT,
    faculty TEXT,
    day TEXT,
    start_time TEXT,
    end_time TEXT
)
""")

# ASSIGNMENTS
cursor.execute("""
CREATE TABLE IF NOT EXISTS assignments(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    title TEXT,
    subject TEXT,
    deadline TEXT,
    priority TEXT,
    status TEXT
)
""")

# EXAMS
cursor.execute("""
CREATE TABLE IF NOT EXISTS exams(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    subject TEXT,
    exam_date TEXT,
    exam_time TEXT,
    end_time TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")