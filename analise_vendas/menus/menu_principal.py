from menus.menu_produto import menu_produto
from menus.menu_compra import menu_compra
from menus.menu_venda import menu_venda
from menus.menu_analise import menu_analise


def menu_principal():
    while True:
        print("\n========== ANALISADOR DE VENDAS ==========")
        print("1 - Produtos")
        print("2 - Compras")
        print("3 - Vendas")
        print("4 - Análises")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_produto()

        elif opcao == "2":
            menu_compra()

        elif opcao == "3":
            menu_venda()

        elif opcao == "4":
            menu_analise()

        elif opcao == "5":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida. Digite novamente.")