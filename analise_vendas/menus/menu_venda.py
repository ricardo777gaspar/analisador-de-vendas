from services.venda_service import (
    registrar_venda,
    listar_vendas,
    alterar_venda,
    excluir_venda
)


def menu_venda():

    while True:
        print("\n=== MENU DE VENDAS ===")
        print("1 - Registrar venda")
        print("2 - Listar vendas")
        print("3 - Alterar venda")
        print("4 - Excluir venda")
        print("5 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            registrar_venda()

        elif opcao == "2":
            listar_vendas()

        elif opcao == "3":
            alterar_venda()

        elif opcao == "4":
            excluir_venda()

        elif opcao == "5":
            break

        else:
            print("Opção inválida. Digite novamente.")