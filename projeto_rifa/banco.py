import sqlite3

# Cria/abre arquivo do banco
conexao = sqlite3.connect('rifa.db')
cursor = conexao.cursor()

# Cria a tabela de sorteios
cursor.execute('''
CREATE TABLE IF NOT EXISTS sorteios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    descricao TEXT NOT NULL
)
''')

# Fecha a conexao
conexao.commit()
conexao.close()

print("Banco de dados e tabela criados com sucesso!")