from radar_vagas.banco import (
    salvar_vaga,
    buscar_vagas,
    pesquisar_vagas,
    buscar_vagas_por_tipo
)

vagas = []


def cadastrar_vaga():
    titulo = input("Título da vaga: ")
    while not titulo.strip():
        print("O título é obrigatório!")
        titulo = input("Título da vaga: ")

    empresa = input("Empresa: ")
    while not empresa.strip():
        print("O nome da empresa é obrigatório!")
        empresa = input("Empresa: ")

    descricao = input("Descrição da vaga: ")
    
    while True:
        print("\nTipos de oportunidade:")
        print("1 - Estágio")
        print("2 - Desenvolvedor Júnior")

        opcao_tipo = input("Escolha o tipo: ")

        if opcao_tipo == "1":
            tipo = "Estágio"
            break
        elif opcao_tipo == "2":
            tipo = "Desenvolvedor Júnior"
            break
        else:
            print("Opção inválida. Tente novamente.")

    while True:
        print("\nModalidades:")
        print("1 - Presencial")
        print("2 - Híbrido")
        print("3 - Remoto")

        opcao_modalidade = input("Escolha a modalidade: ")

        if opcao_modalidade == "1":
            modalidade = "Presencial"
            break
        elif opcao_modalidade == "2":
            modalidade = "Híbrido"
            break
        elif opcao_modalidade == "3":
            modalidade = "Remoto"
            break
        else:
            print("Opção inválida. Tente novamente.")

    localizacao = input("Localização da vaga: ")

    link = input("Link da vaga: ")
    while not link.strip():
        print("O link é obrigatório!")
        link = input("Link da vaga: ")

    data_publicacao = input("Data de publicação: ")
    salario = input("Salário: ")
    beneficios = input("Benefícios: ")

    vaga = {
        "titulo": titulo.strip(),
        "empresa": empresa.strip(),
        "descricao": descricao,
        "tipo": tipo,
        "localizacao": localizacao,
        "modalidade": modalidade,
        "link": link.strip(),
        "data_publicacao": data_publicacao,
        "salario": salario,
        "beneficios": beneficios
    }

    vagas.append(vaga)

    salvar_vaga(vaga)

    print("\nVaga cadastrada com sucesso!")


def listar_vagas():
    vagas = buscar_vagas()

    if not vagas:
        print("Nenhuma vaga cadastrada.")

    else:
        for vaga in vagas:
            print("\n========== VAGA ENCONTRADA ==========")
            print(f"ID: {vaga[0]}")
            print(f"Título: {vaga[1]}")
            print(f"Empresa: {vaga[2]}")
            print(f"Descrição: {vaga[3]}")
            print(f"Tipo: {vaga[4]}")
            print(f"Localização: {vaga[5]}")
            print(f"Modalidade: {vaga[6]}")
            print(f"Link: {vaga[7]}")
            print(f"Data de publicação: {vaga[8]}")
            print(f"Salário: {vaga[9]}")
            print(f"Benefícios: {vaga[10]}")
            print("=====================================")


def pesquisar_vagas_menu():
    termo = input("\nDigite o que deseja pesquisar: ").strip()

    if not termo:
        print("Digite um termo para pesquisar.")
        return

    resultados = pesquisar_vagas(termo)

    if not resultados:
        print("Nenhuma oportunidade encontrada.")
        return

    print(f"\nForam encontradas {len(resultados)} oportunidades.")

    for vaga in resultados:
        print("\n======= RESULTADO DA PESQUISA =======")
        print(f"ID: {vaga[0]}")
        print(f"Título: {vaga[1]}")
        print(f"Empresa: {vaga[2]}")
        print(f"Tipo: {vaga[4]}")
        print(f"Modalidade: {vaga[6]}")
        print(f"Link: {vaga[7]}")
        print("=====================================")

def filtrar_vagas_menu():
    print("\n===== FILTRAR VAGAS =====")
    print("1 - Todas")
    print("2 - Estágio")
    print("3 - Desenvolvedor Júnior")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        resultado = buscar_vagas()

    elif opcao == "2":
        resultado = buscar_vagas_por_tipo("Estágio")

    elif opcao == "3":
        resultado = buscar_vagas_por_tipo("Desenvolvedor Júnior")

    else:
        print("Opção inválida!")
        return

    if not resultado:
        print("Nenhuma vaga encontrada.")
        return

    print(f"\nForam encontradas {len(resultado)} oportunidades.")

    for vaga in resultado:
        print("\n========== VAGA ENCONTRADA ==========")
        print(f"ID: {vaga[0]}")
        print(f"Título: {vaga[1]}")
        print(f"Empresa: {vaga[2]}")
        print(f"Tipo: {vaga[4]}")
        print(f"Localização: {vaga[5]}")
        print(f"Modalidade: {vaga[6]}")
        print(f"Link: {vaga[7]}")
        print("=====================================")
