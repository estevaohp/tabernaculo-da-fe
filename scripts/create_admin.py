import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect("database/igreja.db")
cursor = conn.cursor()

# remove usuário antigo
cursor.execute("DELETE FROM usuarios WHERE usuario = 'admin'")

# cria correto com hash
senha_hash = generate_password_hash("123456")

cursor.execute("""
INSERT INTO usuarios (usuario, senha)
VALUES (?, ?)
""", ("admin", senha_hash))

conn.commit()
conn.close()

print("Admin criado com senha 123456")