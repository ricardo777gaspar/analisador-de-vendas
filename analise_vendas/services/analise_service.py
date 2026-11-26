from database import conectar
from datetime import datetime


# =========================================================
# VENDAS POR PERÍODO
# =========================================================

def vendas_por_periodo():

    conexao = conectar()
    cursor = conexao.cursor()

    # ==========================================
    # DATA INICIAL
    # ==========================================

    while True:
        data_inicial = input(
            "Digite a data inicial (DD/MM/AAAA): "
        ).strip()

        if data_inicial == "":
            print("A data inicial não pode ficar vazia.")
            continue

        try:
            data_inicial = datetime.strptime(
                data_inicial,
                "%d/%m/%Y"
            ).date()

        except ValueError:
            print(
                "Data inicial inválida. "
                "Digite no formato DD/MM/AAAA."
            )
            continue

        break

    # ==========================================
    # DATA FINAL
    # ==========================================

    while True:
        data_final = input(
            "Digite a data final (DD/MM/AAAA): "
        ).strip()

        if data_final == "":
            print("A data final não pode ficar vazia.")
            continue

        try:
            data_final = datetime.strptime(
                data_final,
                "%d/%m/%Y"
            ).date()

        except ValueError:
            print(
                "Data final inválida. "
                "Digite no formato DD/MM/AAAA."
            )
            continue

        if data_final < data_inicial:
            print(
                "A data final não pode ser anterior "
                "à data inicial."
            )
            continue

        break

    # ==========================================
    # ESCOLHER ORDENAÇÃO
    # ==========================================

    while True:

        print("\nComo deseja ordenar?")
        print("1 - Mais vendido para menos vendido")
        print("2 - Menos vendido para mais vendido")

        opcao_ordem = input(
            "Escolha uma opção: "
        ).strip()

        if opcao_ordem == "1":
            ordem = "DESC"
            break

        elif opcao_ordem == "2":
            ordem = "ASC"
            break

        else:
            print("Opção inválida. Digite novamente.")

    # ==========================================
    # CONSULTA
    # ==========================================

    consulta = f"""
        SELECT
            produto.nome,
            produto.tipo,
            SUM(venda.quantidade_venda) AS total_vendido

        FROM venda

        JOIN produto
            ON venda.produto_id = produto.produto_id

        WHERE venda.data_venda
            BETWEEN %s AND %s

        GROUP BY
            produto.produto_id,
            produto.nome,
            produto.tipo

        ORDER BY total_vendido {ordem};
    """

    cursor.execute(
        consulta,
        (
            data_inicial,
            data_final
        )
    )

    resultados = cursor.fetchall()

    # ==========================================
    # RESULTADOS
    # ==========================================

    if not resultados:

        print(
            "\nNenhuma venda encontrada "
            "no período informado."
        )

    else:

        print("\n================================")
        print("       VENDAS POR PRODUTO")
        print("================================")

        print(
            f"Período: "
            f"{data_inicial.strftime('%d/%m/%Y')} "
            f"até "
            f"{data_final.strftime('%d/%m/%Y')}"
        )

        for resultado in resultados:

            print("\n------------------------------")

            print(
                f"Produto: {resultado[0]}"
            )

            print(
                f"Tipo: {resultado[1]}"
            )

            print(
                f"Quantidade vendida: "
                f"{resultado[2]}"
            )

    cursor.close()
    conexao.close()


# =========================================================
# COMPARAR DOIS PERÍODOS
# =========================================================

def comparar_periodos():

    conexao = conectar()
    cursor = conexao.cursor()

    # =====================================================
    # PRIMEIRO PERÍODO
    # =====================================================

    print("\n=== PRIMEIRO PERÍODO ===")

    while True:

        inicio_1 = input(
            "Data inicial (DD/MM/AAAA): "
        ).strip()

        if inicio_1 == "":
            print("A data não pode ficar vazia.")
            continue

        try:
            inicio_1 = datetime.strptime(
                inicio_1,
                "%d/%m/%Y"
            ).date()

        except ValueError:
            print(
                "Data inválida. "
                "Digite no formato DD/MM/AAAA."
            )
            continue

        break

    while True:

        fim_1 = input(
            "Data final (DD/MM/AAAA): "
        ).strip()

        if fim_1 == "":
            print("A data não pode ficar vazia.")
            continue

        try:
            fim_1 = datetime.strptime(
                fim_1,
                "%d/%m/%Y"
            ).date()

        except ValueError:
            print(
                "Data inválida. "
                "Digite no formato DD/MM/AAAA."
            )
            continue

        if fim_1 < inicio_1:
            print(
                "A data final não pode ser "
                "anterior à data inicial."
            )
            continue

        break

    # =====================================================
    # SEGUNDO PERÍODO
    # =====================================================

    print("\n=== SEGUNDO PERÍODO ===")

    while True:

        inicio_2 = input(
            "Data inicial (DD/MM/AAAA): "
        ).strip()

        if inicio_2 == "":
            print("A data não pode ficar vazia.")
            continue

        try:
            inicio_2 = datetime.strptime(
                inicio_2,
                "%d/%m/%Y"
            ).date()

        except ValueError:
            print(
                "Data inválida. "
                "Digite no formato DD/MM/AAAA."
            )
            continue

        break

    while True:

        fim_2 = input(
            "Data final (DD/MM/AAAA): "
        ).strip()

        if fim_2 == "":
            print("A data não pode ficar vazia.")
            continue

        try:
            fim_2 = datetime.strptime(
                fim_2,
                "%d/%m/%Y"
            ).date()

        except ValueError:
            print(
                "Data inválida. "
                "Digite no formato DD/MM/AAAA."
            )
            continue

        if fim_2 < inicio_2:
            print(
                "A data final não pode ser "
                "anterior à data inicial."
            )
            continue

        break

    # =====================================================
    # CONSULTA
    # =====================================================

    cursor.execute(
        """
        SELECT
            produto.produto_id,
            produto.nome,
            produto.tipo,

            COALESCE(
                SUM(
                    CASE
                        WHEN venda.data_venda
                            BETWEEN %s AND %s
                        THEN venda.quantidade_venda
                        ELSE 0
                    END
                ),
                0
            ) AS periodo_1,

            COALESCE(
                SUM(
                    CASE
                        WHEN venda.data_venda
                            BETWEEN %s AND %s
                        THEN venda.quantidade_venda
                        ELSE 0
                    END
                ),
                0
            ) AS periodo_2

        FROM produto

        LEFT JOIN venda
            ON produto.produto_id = venda.produto_id

        GROUP BY
            produto.produto_id,
            produto.nome,
            produto.tipo;
        """,
        (
            inicio_1,
            fim_1,
            inicio_2,
            fim_2
        )
    )

    resultados = cursor.fetchall()

    # =====================================================
    # REMOVER PRODUTOS SEM VENDAS NOS DOIS PERÍODOS
    # =====================================================

    resultados = [
        resultado
        for resultado in resultados
        if resultado[3] > 0 or resultado[4] > 0
    ]

    if not resultados:

        print(
            "\nNenhuma venda encontrada "
            "nos períodos informados."
        )

        cursor.close()
        conexao.close()

        return

    # =====================================================
    # ESCOLHER ORDENAÇÃO
    # =====================================================

    while True:

        print("\nComo deseja ordenar a comparação?")

        print(
            "1 - Mais vendido no período 1"
        )

        print(
            "2 - Menos vendido no período 1"
        )

        print(
            "3 - Mais vendido no período 2"
        )

        print(
            "4 - Menos vendido no período 2"
        )

        print(
            "5 - Maior crescimento"
        )

        print(
            "6 - Maior queda"
        )

        opcao = input(
            "Escolha uma opção: "
        ).strip()

        # MAIS VENDIDO NO PERÍODO 1
        if opcao == "1":

            resultados.sort(
                key=lambda resultado: resultado[3],
                reverse=True
            )

            break

        # MENOS VENDIDO NO PERÍODO 1
        elif opcao == "2":

            resultados.sort(
                key=lambda resultado: resultado[3]
            )

            break

        # MAIS VENDIDO NO PERÍODO 2
        elif opcao == "3":

            resultados.sort(
                key=lambda resultado: resultado[4],
                reverse=True
            )

            break

        # MENOS VENDIDO NO PERÍODO 2
        elif opcao == "4":

            resultados.sort(
                key=lambda resultado: resultado[4]
            )

            break

        # MAIOR CRESCIMENTO
        elif opcao == "5":

            resultados.sort(
                key=lambda resultado:
                    resultado[4] - resultado[3],
                reverse=True
            )

            break

        # MAIOR QUEDA
        elif opcao == "6":

            resultados.sort(
                key=lambda resultado:
                    resultado[4] - resultado[3]
            )

            break

        else:

            print(
                "Opção inválida. "
                "Digite novamente."
            )

    # =====================================================
    # CABEÇALHO
    # =====================================================

    print("\n================================")
    print("      COMPARAÇÃO DE VENDAS")
    print("================================")

    print(
        "\nPeríodo 1: "
        f"{inicio_1.strftime('%d/%m/%Y')} "
        "até "
        f"{fim_1.strftime('%d/%m/%Y')}"
    )

    print(
        "Período 2: "
        f"{inicio_2.strftime('%d/%m/%Y')} "
        "até "
        f"{fim_2.strftime('%d/%m/%Y')}"
    )

    # =====================================================
    # RESULTADOS
    # =====================================================

    for resultado in resultados:

        nome = resultado[1]
        tipo = resultado[2]

        periodo_1 = resultado[3]
        periodo_2 = resultado[4]

        diferenca = (
            periodo_2 - periodo_1
        )

        print("\n------------------------------")

        print(
            f"Produto: {nome}"
        )

        print(
            f"Tipo: {tipo}"
        )

        print(
            f"Quantidade no período 1: "
            f"{periodo_1}"
        )

        print(
            f"Quantidade no período 2: "
            f"{periodo_2}"
        )

        print(
            f"Diferença: "
            f"{diferenca:+}"
        )

    cursor.close()
    conexao.close()

def estoque_atual():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT
            produto.nome,
            produto.tipo,

            COALESCE(
                (
                    SELECT SUM(compra.quantidade_compra)
                    FROM compra
                    WHERE compra.produto_id = produto.produto_id
                ),
                0
            ) AS total_comprado,

            COALESCE(
                (
                    SELECT SUM(venda.quantidade_venda)
                    FROM venda
                    WHERE venda.produto_id = produto.produto_id
                ),
                0
            ) AS total_vendido

        FROM produto

        ORDER BY produto.nome;
        """
    )

    resultados = cursor.fetchall()

    if not resultados:
        print("\nNenhum produto cadastrado.")

    else:
        print("\n========== ESTOQUE ATUAL ==========")

        for resultado in resultados:

            nome = resultado[0]
            tipo = resultado[1]
            total_comprado = resultado[2]
            total_vendido = resultado[3]

            estoque = total_comprado - total_vendido

            print("\n------------------------------")
            print(f"Produto: {nome}")
            print(f"Tipo: {tipo}")
            print(f"Total comprado: {total_comprado}")
            print(f"Total vendido: {total_vendido}")
            print(f"Estoque atual: {estoque}")

    cursor.close()
    conexao.close()