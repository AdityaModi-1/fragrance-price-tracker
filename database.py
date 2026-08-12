import sqlite3
import datetime

def init_db():
    conn = sqlite3.connect('colognes.db')
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS colognes (
            id INTEGER PRIMARY KEY,
            brand TEXT NOT NULL,
            designer TEXT NOT NULL,
            concentration TEXT NOT NULL,
            url TEXT UNIQUE NOT NULL
            )
    """)

    cursor.execute("""
            CREATE TABLE IF NOT EXISTS price_data (
                id INTEGER PRIMARY KEY,
                cologne_id INTEGER NOT NULL,
                price REAL NOT NULL,
                scraped_at TEXT NOT NULL,
                FOREIGN KEY (cologne_id) REFERENCES colognes (id)
                )
    """)

    conn.commit()
    conn.close()
    print("Database and Tables have been initialized successfully!")


def insert_cologne(brand, designer, concentration, price, url):
    conn = sqlite3.connect('colognes.db')
    cursor = conn.cursor()

    cursor.execute("""
            INSERT OR IGNORE INTO colognes (brand, designer, concentration, url)
            VALUES (?, ?, ?, ?)
        """, (brand, designer, concentration, url))

    cursor.execute("SELECT id FROM colognes WHERE url = ?", (url,))
    cologne_id = cursor.fetchone()[0]

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO price_data (cologne_id, price, scraped_at)
        VALUES (?, ?, ?)
    """, (cologne_id, price, timestamp))

    conn.commit()
    conn.close()
    print(f"SAVED TO DB: {brand} | {price} | {timestamp}")