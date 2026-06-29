import sqlite3

conn = sqlite3.connect("database/igreja.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT NOT NULL UNIQUE,
    senha TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Tabela usuarios criada com sucesso!")