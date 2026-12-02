vagas = []

def cadastrar_vaga():
    titulo = input("Título da vaga: ")
    empresa = input("Empresa: ")
    descricao = input("Descrição da vaga: ")
    tipo = input("Tipo da vaga: ")
    localizacao = input("Localização da vaga: ")
    modalidade = input("Modalidade da vaga: ")
    link = input("Link da vaga: ")
    data_publicacao = input("Data de publicação: ")
    salario = input("Salário: ")
    beneficios = input("Benefícios: ")

    vaga = {
        "titulo": titulo,
        "empresa": empresa,
        "descricao": descricao,
        "tipo": tipo,
        "localizacao": localizacao,
        "modalidade": modalidade,
        "link": link,
        "data_publicacao": data_publicacao,
        "salario": salario,
        "beneficios": beneficios
    }

    vagas.append(vaga)

    print("\nVaga cadastrada com sucesso!")



def listar_vagas():
    if not vagas:
        print("Nenhuma vaga cadastrada.")

    else:
        for vaga in vagas:
            print("\n======= VAGA ENCONTRADA =======")
            print(f"Título: {vaga['titulo']}")
            print(f"Empresa: {vaga['empresa']}")
            print(f"Tipo: {vaga['tipo']}")
            print(f"Modalidade: {vaga['modalidade']}")
            print(f"Localização: {vaga['localizacao']}")
            print(f"Link: {vaga['link']}")
            print("===============================")
