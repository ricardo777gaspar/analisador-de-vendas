from services.produto_service import (
    cadastrar_produto,
    listar_produtos,
    alterar_produto,
    excluir_produto
)


def menu_produto():

    while True:
        print("\n=== MENU DE PRODUTOS ===")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Alterar produto")
        print("4 - Excluir produto")
        print("5 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()

        elif opcao == "2":
            listar_produtos()

        elif opcao == "3":
            alterar_produto()

        elif opcao == "4":
            excluir_produto()

        elif opcao == "5":
            break

        else:
            print("Opção inválida.")