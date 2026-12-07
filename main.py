
import versao

from radar_vagas.cadastro import (
    cadastrar_vaga,
    listar_vagas,
    pesquisar_vagas_menu,
    filtrar_vagas_menu,
    excluir_vaga_menu
)

from radar_vagas.banco import criar_tabela


def iniciar_radar():
    criar_tabela()

    print("INICIANDO O SISTEMA, AGUARDE...")
    print(f"\n======== RADAR VAGAS {versao.versao} ========")

    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1 - Cadastrar vaga")
        print("2 - Listar vagas")
        print("3 - Pesquisar vagas")
        print("4 - Filtrar vagas por tipo")
        print("5 - Excluir vaga")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_vaga()

        elif opcao == "2":
            listar_vagas()

        elif opcao == "3":
            pesquisar_vagas_menu()

        elif opcao == "4":
            filtrar_vagas_menu()

        elif opcao == "5":
            excluir_vaga_menu()

        elif opcao == "0":
            print("\nEncerrando RadarVagas...")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    iniciar_radar()
