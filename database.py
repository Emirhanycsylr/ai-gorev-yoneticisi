import sqlite3

DB_ADI = "gorevler.db"

def baglan():
    conn = sqlite3.connect(DB_ADI)
    conn.row_factory = sqlite3.Row
    return conn

def tablo_olustur():
    conn = baglan()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS gorevler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kullanici TEXT NOT NULL DEFAULT 'genel',
            ad TEXT NOT NULL,
            bitti INTEGER NOT NULL DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()