import random
import sqlite3
import os
from datetime import datetime, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), 'dados.db')

def get_conn():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.execute('PRAGMA journal_mode=WAL')
    conn.row_factory = sqlite3.Row
    return conn

def seed():
    conn = get_conn()
    conn.execute('''CREATE TABLE IF NOT EXISTS leituras (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        temperatura REAL NOT NULL,
        umidade REAL NOT NULL,
        pressao REAL,
        localizacao TEXT DEFAULT 'Lab',
        timestamp DATETIME DEFAULT (datetime('now','localtime'))
    )''')
    conn.commit()

    base_time = datetime.now() - timedelta(hours=48)
    locais = ['Lab', 'Externo', 'Sala A', 'Telhado']

    for i in range(35):
        ts = base_time + timedelta(minutes=i * 80)
        temperatura = round(random.uniform(18.0, 35.0), 1)
        umidade = round(random.uniform(40.0, 90.0), 1)
        pressao = round(random.uniform(1000.0, 1025.0), 1)
        localizacao = random.choice(locais)
        conn.execute(
            'INSERT INTO leituras (temperatura, umidade, pressao, localizacao, timestamp) VALUES (?, ?, ?, ?, ?)',
            (temperatura, umidade, pressao, localizacao, ts.strftime('%Y-%m-%d %H:%M:%S'))
        )

    conn.commit()
    total = conn.execute('SELECT COUNT(*) FROM leituras').fetchone()[0]
    conn.close()
    print(f'[SEED] Banco populado com sucesso! Total de leituras: {total}')

if __name__ == '__main__':
    seed()
