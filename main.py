import versao
from radar_vagas.cadastro import cadastrar_vaga, listar_vagas


def iniciar_radar():
    print("INICIANDO O SISTEMA, AGUARDE...")
    print(f"\n======== RADAR VAGAS {versao.versao} ========")

    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1 - Cadastrar vaga")
        print("2 - Listar vagas")
        print("3 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_vaga()

        elif opcao == "2":
            listar_vagas()

        elif opcao == "3":
            print("\nEncerrando RadarVagas...")
            break

        else:
            print("\nOpção inválida. Tente novamente.")

if __name__ == "__main__":
    iniciar_radar()
