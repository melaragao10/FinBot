import sqlite3
from datetime import datetime

DB_NAME = "finbot.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            tipo TEXT NOT NULL,
            valor REAL NOT NULL,
            categoria TEXT NOT NULL,
            descricao TEXT,
            data TEXT NOT NULL,
            criado_em TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def salvar_transacao(user_id, tipo, valor, categoria, descricao, data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transacoes 
        (user_id, tipo, valor, categoria, descricao, data, criado_em)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        str(user_id),
        tipo,
        float(valor),
        categoria,
        descricao,
        data,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def buscar_transacoes(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT tipo, valor, categoria, descricao, data
        FROM transacoes
        WHERE user_id = ?
        ORDER BY data DESC
    """, (str(user_id),))

    dados = cursor.fetchall()
    conn.close()

    return dados


def apagar_transacoes(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM transacoes
        WHERE user_id = ?
    """, (str(user_id),))

    conn.commit()
    conn.close()