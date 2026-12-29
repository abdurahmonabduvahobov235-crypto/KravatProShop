import sqlite3
from config import DB_PATH


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(str(DB_PATH))
    c.row_factory = sqlite3.Row
    return c


def init_db():
    with connect() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER UNIQUE,
            username TEXT,
            full_name TEXT
        );

        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY,
            code TEXT UNIQUE,
            name_uz TEXT,
            name_ru TEXT,
            description_uz TEXT,
            description_ru TEXT,
            price REAL,
            stock INTEGER DEFAULT 0,
            image_url TEXT DEFAULT '',
            active INTEGER DEFAULT 1,
            price_with_mattress REAL,
            price_without_mattress REAL,
            discount_price REAL,
            dimensions TEXT DEFAULT '',
            material TEXT DEFAULT '',
            mattress_count INTEGER DEFAULT 0,
            article TEXT DEFAULT ''
        );

        CREATE TABLE IF NOT EXISTS orders(
            id INTEGER PRIMARY KEY,
            order_no TEXT UNIQUE,
            customer TEXT,
            phone TEXT,
            address TEXT,
            product_id INTEGER,
            quantity INTEGER,
            total REAL,
            advance REAL,
            status TEXT DEFAULT 'Yangi',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """)
