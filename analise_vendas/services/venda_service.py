from database import conectar
from datetime import datetime


def registrar_venda():

    conexao = conectar()
    cursor = conexao.cursor()

    # ==========================================
    # VALIDAR PRODUTO
    # ==========================================

    while True:
        nome = input("Digite o nome do produto: ").strip()

        if nome == "":
            print("Nome inválido. Digite novamente.")
            continue

        cursor.execute(
            """
            SELECT produto_id
            FROM produto
            WHERE nome = %s
            """,
            (nome,)
        )

        produto = cursor.fetchone()

        if produto is None:
            print("Produto não encontrado. Digite novamente.")
            continue

        produto_id = produto[0]

        break

    # ==========================================
    # CALCULAR ESTOQUE ATUAL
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

    estoque_atual = total_comprado - total_vendido

    print(f"Estoque atual de {nome}: {estoque_atual}")

    # ==========================================
    # VALIDAR QUANTIDADE DA VENDA
    # ==========================================

    while True:
        quantidade = input(
            "Digite a quantidade vendida: "
        ).strip()

        if quantidade == "":
            print("A quantidade não pode ficar vazia.")
            continue

        try:
            quantidade = int(quantidade)

        except ValueError:
            print(
                "Quantidade inválida. Digite um número inteiro."
            )
            continue

        if quantidade <= 0:
            print(
                "A quantidade deve ser maior que zero."
            )
            continue

        if quantidade > estoque_atual:
            print(
                f"Estoque insuficiente. "
                f"Estoque disponível: {estoque_atual}."
            )
            continue

        break

    # ==========================================
    # VALIDAR DATA DA VENDA
    # ==========================================

    while True:
        data = input(
            "Digite a data da venda (DD/MM/AAAA): "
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

    # ==========================================
    # REGISTRAR VENDA
    # ==========================================

    cursor.execute(
        """
        INSERT INTO venda (
            produto_id,
            quantidade_venda,
            data_venda
        )
        VALUES (%s, %s, %s)
        """,
        (produto_id, quantidade, data)
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    print("Venda registrada com sucesso!")

def listar_vendas():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT
            venda.venda_id,
            produto.nome,
            produto.tipo,
            venda.quantidade_venda,
            venda.data_venda
        FROM venda
        JOIN produto
            ON venda.produto_id = produto.produto_id
        ORDER BY venda.data_venda;
        """
    )

    vendas = cursor.fetchall()

    if not vendas:
        print("Nenhuma venda cadastrada.")

    else:
        print("\n=== VENDAS CADASTRADAS ===")

        for venda in vendas:
            print(
                f"ID: {venda[0]} | "
                f"Produto: {venda[1]} | "
                f"Tipo: {venda[2]} | "
                f"Quantidade: {venda[3]} | "
                f"Data: {venda[4]}"
            )

    cursor.close()
    conexao.close()

def alterar_venda():

    while True:
        venda_id = input(
            "Digite o ID da venda que deseja alterar: "
        ).strip()

        if venda_id == "":
            print("ID inválido.")
            continue

        try:
            venda_id = int(venda_id)

        except ValueError:
            print("O ID deve ser um número inteiro.")
            continue

        break

    conexao = conectar()
    cursor = conexao.cursor()

    # Procurar a venda
    cursor.execute(
        """
        SELECT
            venda.venda_id,
            venda.produto_id,
            produto.nome,
            venda.quantidade_venda,
            venda.data_venda
        FROM venda
        JOIN produto
            ON venda.produto_id = produto.produto_id
        WHERE venda.venda_id = %s
        """,
        (venda_id,)
    )

    venda = cursor.fetchone()

    if venda is None:
        print("Venda não encontrada.")
        cursor.close()
        conexao.close()
        return

    produto_id = venda[1]
    nome_produto = venda[2]
    quantidade_atual = venda[3]

    print("\nVenda encontrada:")
    print(f"Produto: {nome_produto}")
    print(f"Quantidade: {quantidade_atual}")
    print(f"Data: {venda[4]}")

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

        # Total comprado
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

        # Quantidade máxima permitida para esta venda
        quantidade_disponivel = (
            total_comprado
            - total_vendido
            + quantidade_atual
        )

        print(
            f"Quantidade máxima disponível: "
            f"{quantidade_disponivel}"
        )

        while True:
            nova_quantidade = input(
                "Digite a nova quantidade: "
            ).strip()

            if nova_quantidade == "":
                print("A quantidade não pode ficar vazia.")
                continue

            try:
                nova_quantidade = int(nova_quantidade)

            except ValueError:
                print("Digite um número inteiro.")
                continue

            if nova_quantidade <= 0:
                print(
                    "A quantidade deve ser maior que zero."
                )
                continue

            if nova_quantidade > quantidade_disponivel:
                print(
                    "Estoque insuficiente."
                )
                print(
                    f"Quantidade máxima disponível: "
                    f"{quantidade_disponivel}"
                )
                continue

            break

    # ==========================================
    # ALTERAR DATA
    # ==========================================

    if opcao == "2" or opcao == "3":

        while True:
            nova_data = input(
                "Digite a nova data (DD/MM/AAAA): "
            ).strip()

            if nova_data == "":
                print("A data não pode ficar vazia.")
                continue

            try:
                nova_data = datetime.strptime(
                    nova_data,
                    "%d/%m/%Y"
                ).date()

            except ValueError:
                print(
                    "Data inválida. Digite novamente."
                )
                continue

            break

    # ==========================================
    # EXECUTAR UPDATE
    # ==========================================

    if opcao == "1":

        cursor.execute(
            """
            UPDATE venda
            SET quantidade_venda = %s
            WHERE venda_id = %s
            """,
            (nova_quantidade, venda_id)
        )

    elif opcao == "2":

        cursor.execute(
            """
            UPDATE venda
            SET data_venda = %s
            WHERE venda_id = %s
            """,
            (nova_data, venda_id)
        )

    elif opcao == "3":

        cursor.execute(
            """
            UPDATE venda
            SET quantidade_venda = %s,
                data_venda = %s
            WHERE venda_id = %s
            """,
            (
                nova_quantidade,
                nova_data,
                venda_id
            )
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

    print("Venda alterada com sucesso!")

def excluir_venda():

    while True:
        venda_id = input(
            "Digite o ID da venda que deseja excluir: "
        ).strip()

        if venda_id == "":
            print("ID inválido. Digite novamente.")
            continue

        try:
            venda_id = int(venda_id)

        except ValueError:
            print("O ID deve ser um número inteiro.")
            continue

        break

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT
            venda.venda_id,
            produto.nome,
            venda.quantidade_venda,
            venda.data_venda
        FROM venda
        JOIN produto
            ON venda.produto_id = produto.produto_id
        WHERE venda.venda_id = %s
        """,
        (venda_id,)
    )

    venda = cursor.fetchone()

    if venda is None:
        print("Venda não encontrada.")
        cursor.close()
        conexao.close()
        return

    print("\nVenda encontrada:")
    print(f"Produto: {venda[1]}")
    print(f"Quantidade: {venda[2]}")
    print(f"Data: {venda[3]}")

    confirmacao = input(
        "\nTem certeza que deseja excluir esta venda? (S/N): "
    ).strip().upper()

    if confirmacao == "S":

        cursor.execute(
            """
            DELETE FROM venda
            WHERE venda_id = %s
            """,
            (venda_id,)
        )

        conexao.commit()

        print("Venda excluída com sucesso!")

    else:
        print("Exclusão cancelada.")

    cursor.close()
    conexao.close()