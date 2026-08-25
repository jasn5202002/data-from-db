import sqlite3

conn = sqlite3.connect('shop.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price INTEGER,
    image TEXT
)
''')

cursor.execute(
    "INSERT INTO products VALUES (?, ?, ?, ?)",
    (1, '巧克力', 100, 'c1.JPG')
)

cursor.execute(
    "INSERT INTO products VALUES (?, ?, ?, ?)",
    (2, '餅乾', 80, 'c2.JPG')
)

cursor.execute(
    "INSERT INTO products VALUES (?, ?, ?, ?)",
    (3, '糖果', 60, 'c3.JPG')
)

conn.commit()
conn.close()

print("資料庫建立完成")
