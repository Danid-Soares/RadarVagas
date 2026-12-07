import sqlite3
import unicodedata

def normalizar_texto(texto):
    texto = texto.strip().lower()

    texto = unicodedata.normalize("NFD", texto)

    texto = "".join(
        caractere
        for caractere in texto
        if unicodedata.category(caractere) != "Mn"
    )

    return texto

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

def salvar_vaga(vaga):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO vagas (
            titulo, empresa, descricao, tipo,
            localizacao, modalidade, link,
            data_publicacao, salario, beneficios
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        vaga["titulo"],
        vaga["empresa"],
        vaga["descricao"],
        vaga["tipo"],
        vaga["localizacao"],
        vaga["modalidade"],
        vaga["link"],
        vaga["data_publicacao"],
        vaga["salario"],
        vaga["beneficios"]
    ))

    conexao.commit()
    conexao.close()

    print("Vaga salva no banco de dados!")


def buscar_vagas():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM vagas")

    vagas = cursor.fetchall()

    conexao.close()

    return vagas

variacoes = {
    "estagio": ["estagio", "estagiario", "estagiaria"],
    "estagiario": ["estagiario", "estagio", "estagiaria"],
    "estagiaria": ["estagiaria", "estagio", "estagiario"]
}


def pesquisar_vagas(termo):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM vagas")
    todas_vagas = cursor.fetchall()

    conexao.close()

    termo = normalizar_texto(termo)

    termos_pesquisa = variacoes.get(termo, [termo])

    vagas_encontradas = []

    for vaga in todas_vagas:
        titulo = normalizar_texto(vaga[1])
        empresa = normalizar_texto(vaga[2])
        descricao = normalizar_texto(vaga[3] or "")

        for palavra in termos_pesquisa:
            if (
                palavra in titulo
                or palavra in empresa
                or palavra in descricao
            ):
                vagas_encontradas.append(vaga)
                break

    return vagas_encontradas

def buscar_vagas_por_tipo(tipo):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT * FROM vagas
        WHERE tipo = ?
    """, (tipo,))

    vagas = cursor.fetchall()

    conexao.close()

    return vagas

def filtrar_vagas(tipo=None, modalidade=None, localizacao=None):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    consulta = "SELECT * FROM vagas WHERE 1=1"
    parametros = []

    if tipo:
        consulta += " AND tipo = ?"
        parametros.append(tipo)

    if modalidade:
        consulta += " AND modalidade = ?"
        parametros.append(modalidade)

    if localizacao:
        consulta += " AND localizacao LIKE ?"
        parametros.append(f"%{localizacao}%")

    cursor.execute(consulta, parametros)

    vagas = cursor.fetchall()

    conexao.close()

    return vagas

def excluir_vaga(id_vaga):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM vagas WHERE id = ?",
        (id_vaga,)
    )

    conexao.commit()

    resultado = cursor.rowcount

    conexao.close()

    return resultado