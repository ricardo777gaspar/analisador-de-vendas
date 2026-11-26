from services.analise_service import (
    vendas_por_periodo,
    comparar_periodos,
    estoque_atual
)


def menu_analise():

    while True:
        print("\n========== MENU DE ANÁLISES ==========")
        print("1 - Vendas por período")
        print("2 - Comparar vendas entre dois períodos")
        print("3 - Estoque atual")
        print("4 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            vendas_por_periodo()

        elif opcao == "2":
            comparar_periodos()

        elif opcao == "3":
            estoque_atual()

        elif opcao == "4":
            break

        else:
            print("Opção inválida. Digite novamente.")