import sqlite3

conexao = sqlite3.connect('rifa.db')
cursor = conexao.cursor()

# Cria a tabela de participantes
cursor.execute('''
CREATE TABLE IF NOT EXISTS participantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    numero INTEGER NOT NULL,
    sorteio_id INTEGER NOT NULL,
    FOREIGN KEY (sorteio_id) REFERENCES sorteios (id)
    UNIQUE(numero, sorteio_id)
)
''')

conexao.commit()
conexao.close()

print("Tabela de participantes criada com sucesso!")