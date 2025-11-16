from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import random

app = Flask(__name__)

# Função auxiliar para conectar ao banco
def conectar_banco():
    conexao = sqlite3.connect('rifa.db')
    conexao.row_factory = sqlite3.Row
    return conexao

# Pagina inicial (formulario de criacao)
@app.route('/')
def home():
    return render_template('criar_rifa.html')

# Rota que recebe o formulário e salva os dados
@app.route('/criar', methods=['POST'])
def criar():
    nome = request.form['nome_rifa']
    descricao = request.form['descricao']

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute('INSERT INTO sorteios (nome, descricao) VALUES (?, ?)', (nome, descricao))
    conexao.commit()
    conexao.close()

    return redirect(url_for('listar_sorteios'))

# Rota para listar os sorteios criados
@app.route('/sorteios')
def listar_sorteios():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('SELECT * FROM sorteios')
    sorteios = cursor.fetchall()
    conexao.close()
    return render_template('listar_sorteios.html', sorteios=sorteios)

# --- Gerenciar participantes ---
@app.route('/sorteio/<int:sorteio_id>/participantes')
def gerenciar_participantes(sorteio_id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute('SELECT * FROM sorteios WHERE id = ?', (sorteio_id,))
    sorteio = cursor.fetchone()

    cursor.execute('SELECT * FROM participantes WHERE sorteio_id = ? ORDER BY numero ASC', (sorteio_id,))
    participantes = cursor.fetchall()

    conexao.close()
    return render_template('participantes.html', sorteio=sorteio, participantes=participantes)

# --- Adicionar participante ---
@app.route('/sorteio/<int:sorteio_id>/participantes/adicionar', methods=['POST'])
def adicionar_participante(sorteio_id):
    nome = request.form['nome']
    numero = request.form['numero']

    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('INSERT INTO participantes (nome, numero, sorteio_id) VALUES (?, ?, ?)',
                   (nome, numero, sorteio_id))
    conexao.commit()
    conexao.close()

    return redirect(url_for('gerenciar_participantes', sorteio_id=sorteio_id))


# --- Editar participante ---
@app.route('/participante/<int:id>/editar', methods=['GET', 'POST'])
def editar_participante(id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    if request.method == 'POST':
        nome = request.form['nome']
        numero = request.form['numero']
        sorteio_id = request.form['sorteio_id']

        cursor.execute('UPDATE participantes SET nome = ?, numero = ? WHERE id = ?', (nome, numero, id))
        conexao.commit()
        conexao.close()
        return redirect(url_for('gerenciar_participantes', sorteio_id=sorteio_id))

    else:
        cursor.execute('SELECT * FROM participantes WHERE id = ?', (id,))
        participante = cursor.fetchone()
        conexao.close()
        return render_template('editar_participante.html', participante=participante)
    
@app.route('/sorteio/<int:sorteio_id>/realizar')
def realizar_sorteio(sorteio_id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    # Busca o sorteio
    cursor.execute('SELECT * FROM sorteios WHERE id = ?', (sorteio_id,))
    sorteio = cursor.fetchone()

    # Busca os participantes do sorteio
    cursor.execute('SELECT * FROM participantes WHERE sorteio_id = ?', (sorteio_id,))
    participantes = cursor.fetchall()
    conexao.close()

    # Verifica se há participantes
    if not participantes:
        vencedor = None
    else:
        vencedor = random.choice(participantes)

    return render_template('sorteio_final.html', sorteio=sorteio, vencedor=vencedor)

if __name__ == '__main__':
    app.run(debug=True)