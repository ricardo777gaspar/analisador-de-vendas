from database import conectar
from datetime import datetime


def registrar_compra():

    conexao = conectar()
    cursor = conexao.cursor()

    # ==========================
    # VALIDAR PRODUTO
    # ==========================

    while True:
        nome = input("Digite o nome do produto: ").strip()

        if nome == "":
            print("Nome inválido. Digite novamente.")
            continue

        cursor.execute(
            "SELECT produto_id FROM produto WHERE nome = %s",
            (nome,)
        )

        produto = cursor.fetchone()

        if produto is None:
            print("Produto não encontrado. Digite novamente.")
            continue

        break

    # ==========================
    # VALIDAR QUANTIDADE
    # ==========================

    while True:
        quantidade = input("Digite a quantidade comprada: ").strip()

        if quantidade == "":
            print("A quantidade não pode ficar vazia.")
            continue

        try:
            quantidade = int(quantidade)

        except ValueError:
            print("Quantidade inválida. Digite um número inteiro.")
            continue

        if quantidade <= 0:
            print("A quantidade deve ser maior que zero.")
            continue

        break

    # ==========================
    # VALIDAR DATA
    # ==========================

    while True:
        data = input(
            "Digite a data da compra (DD/MM/AAAA): "
        ).strip()

        if data == "":
            print("A data não pode ficar vazia.")
            continue

        try:
            data = datetime.strptime(
                data,
                "%d/%m/%Y"
            ).date()

        except ValueError:
            print(
                "Data inválida. Digite no formato DD/MM/AAAA."
            )
            continue

        break

    # ==========================
    # REGISTRAR COMPRA
    # ==========================

    cursor.execute(
        """
        INSERT INTO compra (
            produto_id,
            quantidade_compra,
            data_compra
        )
        VALUES (%s, %s, %s)
        """,
        (produto[0], quantidade, data)
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    print("Compra registrada com sucesso!")

def listar_compras():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT
            compra.compra_id,
            produto.nome,
            produto.tipo,
            compra.quantidade_compra,
            compra.data_compra
        FROM compra
        JOIN produto
            ON compra.produto_id = produto.produto_id
        ORDER BY compra.data_compra;
        """
    )

    compras = cursor.fetchall()

    if not compras:
        print("Nenhuma compra cadastrada.")

    else:
        print("\n=== COMPRAS CADASTRADAS ===")

        for compra in compras:
            print(
                f"ID: {compra[0]} | "
                f"Produto: {compra[1]} | "
                f"Tipo: {compra[2]} | "
                f"Quantidade: {compra[3]} | "
                f"Data: {compra[4]}"
            )

    cursor.close()
    conexao.close()

def alterar_compra():

    while True:
        compra_id = input(
            "Digite o ID da compra que deseja alterar: "
        ).strip()

        if compra_id == "":
            print("ID inválido.")
            continue

        try:
            compra_id = int(compra_id)

        except ValueError:
            print("O ID deve ser um número inteiro.")
            continue

        break

    conexao = conectar()
    cursor = conexao.cursor()

    # Procurar a compra
    cursor.execute(
        """
        SELECT
            compra.compra_id,
            compra.produto_id,
            produto.nome,
            compra.quantidade_compra,
            compra.data_compra
        FROM compra
        JOIN produto
            ON compra.produto_id = produto.produto_id
        WHERE compra.compra_id = %s
        """,
        (compra_id,)
    )

    compra = cursor.fetchone()

    if compra is None:
        print("Compra não encontrada.")
        cursor.close()
        conexao.close()
        return

    produto_id = compra[1]
    nome_produto = compra[2]
    quantidade_atual = compra[3]

    print("\nCompra encontrada:")
    print(f"Produto: {nome_produto}")
    print(f"Quantidade: {quantidade_atual}")
    print(f"Data: {compra[4]}")

    print("\nO que deseja alterar?")
    print("1 - Quantidade")
    print("2 - Data")
    print("3 - Quantidade e data")
    print("4 - Cancelar")

    opcao = input("Escolha uma opção: ")

    # ==========================================
    # ALTERAR QUANTIDADE
    # ==========================================

    if opcao == "1" or opcao == "3":

        while True:
            quantidade = input(
                "Digite a nova quantidade: "
            ).strip()

            if quantidade == "":
                print("A quantidade não pode ficar vazia.")
                continue

            try:
                quantidade = int(quantidade)

            except ValueError:
                print("Digite um número inteiro.")
                continue

            if quantidade <= 0:
                print("A quantidade deve ser maior que zero.")
                continue

            # Total comprado atualmente
            cursor.execute(
                """
                SELECT COALESCE(SUM(quantidade_compra), 0)
                FROM compra
                WHERE produto_id = %s
                """,
                (produto_id,)
            )

            total_comprado = cursor.fetchone()[0]

            # Total vendido
            cursor.execute(
                """
                SELECT COALESCE(SUM(quantidade_venda), 0)
                FROM venda
                WHERE produto_id = %s
                """,
                (produto_id,)
            )

            total_vendido = cursor.fetchone()[0]

            # Retira a quantidade antiga e coloca a nova
            novo_total_comprado = (
                total_comprado
                - quantidade_atual
                + quantidade
            )

            if novo_total_comprado < total_vendido:
                print(
                    "Alteração não permitida."
                )
                print(
                    f"Já foram vendidas {total_vendido} unidades "
                    f"de {nome_produto}."
                )
                print(
                    "Essa alteração deixaria o estoque negativo."
                )
                continue

            break

    # ==========================================
    # ALTERAR DATA
    # ==========================================

    if opcao == "2" or opcao == "3":

        while True:
            data = input(
                "Digite a nova data (DD/MM/AAAA): "
            ).strip()

            if data == "":
                print("A data não pode ficar vazia.")
                continue

            try:
                data = datetime.strptime(
                    data,
                    "%d/%m/%Y"
                ).date()

            except ValueError:
                print(
                    "Data inválida. Digite novamente."
                )
                continue

            break

    # ==========================================
    # EXECUTAR ALTERAÇÃO
    # ==========================================

    if opcao == "1":

        cursor.execute(
            """
            UPDATE compra
            SET quantidade_compra = %s
            WHERE compra_id = %s
            """,
            (quantidade, compra_id)
        )

    elif opcao == "2":

        cursor.execute(
            """
            UPDATE compra
            SET data_compra = %s
            WHERE compra_id = %s
            """,
            (data, compra_id)
        )

    elif opcao == "3":

        cursor.execute(
            """
            UPDATE compra
            SET quantidade_compra = %s,
                data_compra = %s
            WHERE compra_id = %s
            """,
            (quantidade, data, compra_id)
        )

    elif opcao == "4":
        print("Alteração cancelada.")
        cursor.close()
        conexao.close()
        return

    else:
        print("Opção inválida.")
        cursor.close()
        conexao.close()
        return

    conexao.commit()

    cursor.close()
    conexao.close()

    print("Compra alterada com sucesso!")

def excluir_compra():

    while True:
        compra_id = input(
            "Digite o ID da compra que deseja excluir: "
        ).strip()

        if compra_id == "":
            print("ID inválido. Digite novamente.")
            continue

        try:
            compra_id = int(compra_id)

        except ValueError:
            print("O ID deve ser um número inteiro.")
            continue

        break

    conexao = conectar()
    cursor = conexao.cursor()

    # Procurar a compra
    cursor.execute(
        """
        SELECT
            compra.compra_id,
            compra.produto_id,
            produto.nome,
            compra.quantidade_compra,
            compra.data_compra
        FROM compra
        JOIN produto
            ON compra.produto_id = produto.produto_id
        WHERE compra.compra_id = %s
        """,
        (compra_id,)
    )

    compra = cursor.fetchone()

    if compra is None:
        print("Compra não encontrada.")
        cursor.close()
        conexao.close()
        return

    produto_id = compra[1]
    nome_produto = compra[2]
    quantidade_compra = compra[3]

    print("\nCompra encontrada:")
    print(f"Produto: {nome_produto}")
    print(f"Quantidade: {quantidade_compra}")
    print(f"Data: {compra[4]}")

    # ==========================================
    # CALCULAR ESTOQUE APÓS A EXCLUSÃO
    # ==========================================

    cursor.execute(
        """
        SELECT COALESCE(SUM(quantidade_compra), 0)
        FROM compra
        WHERE produto_id = %s
        """,
        (produto_id,)
    )

    total_comprado = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COALESCE(SUM(quantidade_venda), 0)
        FROM venda
        WHERE produto_id = %s
        """,
        (produto_id,)
    )

    total_vendido = cursor.fetchone()[0]

    total_apos_exclusao = (
        total_comprado - quantidade_compra
    )

    if total_apos_exclusao < total_vendido:
        print("\nNão é possível excluir esta compra.")
        print(
            f"Já foram vendidas {total_vendido} unidades "
            f"de {nome_produto}."
        )
        print(
            "A exclusão deixaria o estoque negativo."
        )

        cursor.close()
        conexao.close()
        return

    # ==========================================
    # CONFIRMAR EXCLUSÃO
    # ==========================================

    confirmacao = input(
        "\nTem certeza que deseja excluir esta compra? (S/N): "
    ).strip().upper()

    if confirmacao == "S":

        cursor.execute(
            """
            DELETE FROM compra
            WHERE compra_id = %s
            """,
            (compra_id,)
        )

        conexao.commit()

        print("Compra excluída com sucesso!")

    else:
        print("Exclusão cancelada.")

    cursor.close()
    conexao.close()