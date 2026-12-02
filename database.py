#sqlite3: built-in python library which helps in communicating with sqlite
import sqlite3
def database():
    #connecting to the database file
    conn=sqlite3.connect("flower_detection.db")
    cursor=conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS monitoring_records(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        image_filename TEXT,
        prediction TEXT,
        confidence REAL,
        temperature REAL,
        temperature REAL,
        humidity REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
        """)
    conn.commit()
    conn.close()
    print("Database and table created successfully!")