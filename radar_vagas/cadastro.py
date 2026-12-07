from datetime import datetime

from radar_vagas.banco import (
    salvar_vaga,
    buscar_vagas,
    pesquisar_vagas,
    filtrar_vagas,
    excluir_vaga
)

def cadastrar_vaga():
    titulo = input("Título da vaga: ")
    while not titulo.strip():
        print("O título é obrigatório!")
        titulo = input("Título da vaga: ")

    empresa = input("Empresa: ")
    while not empresa.strip():
        print("O nome da empresa é obrigatório!")
        empresa = input("Empresa: ")

    descricao = input("Descrição da vaga: ").strip()
    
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

    localizacao = input("Localização da vaga: ").strip()

    link = input("Link da vaga: ")
    while not link.strip():
        print("O link é obrigatório!")
        link = input("Link da vaga: ")

    while True:
        data_publicacao = input("Data de publicação (DD/MM/AAAA): ")

        try:
            datetime.strptime(data_publicacao, "%d/%m/%Y")
            break
        except ValueError:
            print("Data inválida! Utilize o formato DD/MM/AAAA.")

    while True:
        salario = input("Salário (opcional): ").strip()

        if not salario:
            break

        try:
            valor_salario = float(salario.replace(",", "."))

            if valor_salario < 0:
                print("O salário não pode ser negativo!")
                continue

            salario = str(valor_salario)
            break

        except ValueError:
            print("Digite um valor numérico válido!")

    beneficios = input("Benefícios: ").strip()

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

    print("\nTipos de oportunidade:")
    print("1 - Todas")
    print("2 - Estágio")
    print("3 - Desenvolvedor Júnior")

    opcao_tipo = input("Escolha o tipo: ")

    if opcao_tipo == "1":
        tipo = None
    elif opcao_tipo == "2":
        tipo = "Estágio"
    elif opcao_tipo == "3":
        tipo = "Desenvolvedor Júnior"
    else:
        print("Opção inválida!")
        return

    print("\nModalidades:")
    print("1 - Todas")
    print("2 - Presencial")
    print("3 - Híbrido")
    print("4 - Remoto")

    opcao_modalidade = input("Escolha a modalidade: ")

    if opcao_modalidade == "1":
        modalidade = None
    elif opcao_modalidade == "2":
        modalidade = "Presencial"
    elif opcao_modalidade == "3":
        modalidade = "Híbrido"
    elif opcao_modalidade == "4":
        modalidade = "Remoto"
    else:
        print("Opção inválida!")
        return

    localizacao = input("\nDigite a localização (ou deixe vazio): ").strip()

    if not localizacao:
        localizacao = None

    resultados = filtrar_vagas(tipo, modalidade, localizacao)

    if not resultados:
        print("\nNenhuma oportunidade encontrada.")
        return

    print(f"\nForam encontradas {len(resultados)} oportunidades.")

    for vaga in resultados:
        print("\n========== VAGA ENCONTRADA ==========")
        print(f"ID: {vaga[0]}")
        print(f"Título: {vaga[1]}")
        print(f"Empresa: {vaga[2]}")
        print(f"Tipo: {vaga[4]}")
        print(f"Localização: {vaga[5]}")
        print(f"Modalidade: {vaga[6]}")
        print(f"Link: {vaga[7]}")
        print("=====================================")

def excluir_vaga_menu():
    try:
        id_vaga = int(input("\nDigite o ID da vaga que deseja excluir: "))
    except ValueError:
        print("Digite um ID válido!")
        return

    if id_vaga <= 0:
        print("O ID deve ser um número positivo!")
        return

    vagas = buscar_vagas()
    vaga_encontrada = None

    for vaga in vagas:
        if vaga[0] == id_vaga:
            vaga_encontrada = vaga
            break

    if vaga_encontrada is None:
        print("Nenhuma vaga encontrada com esse ID.")
        return

    print("\n===== VAGA SELECIONADA =====")
    print(f"ID: {vaga_encontrada[0]}")
    print(f"Título: {vaga_encontrada[1]}")
    print(f"Empresa: {vaga_encontrada[2]}")

    confirmacao = input(
        "\nDeseja realmente excluir? (s/n): "
    ).strip().lower()

    if confirmacao == "s":
        resultado = excluir_vaga(id_vaga)

        if resultado:
            print("Vaga excluída com sucesso!")
        else:
            print("Não foi possível excluir a vaga.")
    else:
        print("Exclusão cancelada.")
