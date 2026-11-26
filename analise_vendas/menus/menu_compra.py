from services.compra_service import (
    registrar_compra,
    listar_compras,
    alterar_compra,
    excluir_compra
)


def menu_compra():

    while True:
        print("\n=== MENU DE COMPRAS ===")
        print("1 - Registrar compra")
        print("2 - Listar compras")
        print("3 - Alterar compra")
        print("4 - Excluir compra")
        print("5 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            registrar_compra()

        elif opcao == "2":
            listar_compras()

        elif opcao == "3":
            alterar_compra()

        elif opcao == "4":
            excluir_compra()

        elif opcao == "5":
            break

        else:
            print("Opção inválida. Digite novamente.")