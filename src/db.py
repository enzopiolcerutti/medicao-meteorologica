import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'dados.db')
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), 'schema.sql')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.execute('PRAGMA journal_mode=WAL')
    conn.execute('PRAGMA busy_timeout=5000')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    with open(SCHEMA_PATH, 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

def inserir_leitura(temperatura, umidade, pressao=None, localizacao='Lab'):
    conn = get_db_connection()
    cursor = conn.execute(
        'INSERT INTO leituras (temperatura, umidade, pressao, localizacao) VALUES (?, ?, ?, ?)',
        (temperatura, umidade, pressao, localizacao)
    )
    conn.commit()
    id_novo = cursor.lastrowid
    conn.close()
    return id_novo

def listar_leituras(limite=50, offset=0):
    conn = get_db_connection()
    leituras = conn.execute(
        'SELECT * FROM leituras ORDER BY timestamp DESC LIMIT ? OFFSET ?',
        (limite, offset)
    ).fetchall()
    conn.close()
    return [dict(l) for l in leituras]

def contar_leituras():
    conn = get_db_connection()
    total = conn.execute('SELECT COUNT(*) FROM leituras').fetchone()[0]
    conn.close()
    return total

def buscar_leitura(id):
    conn = get_db_connection()
    leitura = conn.execute('SELECT * FROM leituras WHERE id = ?', (id,)).fetchone()
    conn.close()
    return dict(leitura) if leitura else None

def atualizar_leitura(id, dados):
    conn = get_db_connection()
    campos = []
    valores = []
    for campo in ['temperatura', 'umidade', 'pressao', 'localizacao']:
        if campo in dados:
            campos.append(f'{campo} = ?')
            valores.append(dados[campo])
    if not campos:
        conn.close()
        return False
    valores.append(id)
    conn.execute(f'UPDATE leituras SET {", ".join(campos)} WHERE id = ?', valores)
    conn.commit()
    conn.close()
    return True

def deletar_leitura(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM leituras WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return True

def estatisticas():
    conn = get_db_connection()
    row = conn.execute('''
        SELECT
            AVG(temperatura) as temp_media,
            MIN(temperatura) as temp_min,
            MAX(temperatura) as temp_max,
            AVG(umidade) as umid_media,
            MIN(umidade) as umid_min,
            MAX(umidade) as umid_max,
            AVG(pressao) as press_media,
            MIN(pressao) as press_min,
            MAX(pressao) as press_max,
            COUNT(*) as total
        FROM leituras
    ''').fetchone()
    conn.close()
    return dict(row) if row else {}
