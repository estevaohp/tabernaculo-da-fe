import sqlite3

conn = sqlite3.connect("database/igreja.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pedidos_oracao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT,
    pedido TEXT NOT NULL,
    data_envio TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Banco de Dados criado com sucesso")