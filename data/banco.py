import sqlite3

def conectar_banco():
    conexao = sqlite3.connect("data/radarvagas.db")

    return conexao

def criar_tabela():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vagas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            empresa TEXT NOT NULL,
            descricao TEXT,
            tipo TEXT NOT NULL,
            localizacao TEXT,
            modalidade TEXT,
            link TEXT NOT NULL,
            data_publicacao TEXT,
            salario TEXT,
            beneficios TEXT
        )
    """)
    conexao.commit()
    conexao.close()

