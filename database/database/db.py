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
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER UNIQUE,
            username TEXT,
            full_name TEXT
        );

        CREATE TABLE IF NOT EXISTS products (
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

        CREATE TABLE IF NOT EXISTS orders (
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

        data = (
            "00016",
            "Ikki qavatli krovat PREMIUM",
            "Двухъярусная кровать PREMIUM",
            "Ikki to‘liq yotoq joyi, tortmali zinapoya va saqlash qutilari.",
            "Два полноценных спальных места, лестница с ящиками.",
            10650000, 5, "/static/kp00016_pink.jpg",
            10800000, 9600000, 10650000,
            "190 × 90 см; с лестницей 230 × 90 см; высота 180 см",
            "Натуральное дерево + MDF", 2, "#00016"
        )

        c.execute("""
        INSERT OR IGNORE INTO products
        (code,name_uz,name_ru,description_uz,description_ru,
        price,stock,image_url,price_with_mattress,
        price_without_mattress,discount_price,dimensions,
        material,mattress_count,article)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, data)
