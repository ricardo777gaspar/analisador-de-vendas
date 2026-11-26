from database import conectar


# =========================================================
# CADASTRAR PRODUTO
# =========================================================

def cadastrar_produto():

    while True:
        nome = input("Digite o nome do produto: ").strip()

        if nome == "":
            print("Nome inválido. Digite novamente.")
            continue

        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT produto_id FROM produto WHERE nome = %s",
            (nome,)
        )

        produto_existente = cursor.fetchone()

        if produto_existente is not None:
            print("Já existe um produto com esse nome.")
            cursor.close()
            conexao.close()
            continue

        tipo = input("Digite o tipo do produto: ").strip()

        if tipo == "":
            print("Tipo inválido. Digite novamente.")
            cursor.close()
            conexao.close()
            continue

        cursor.execute(
            """
            INSERT INTO produto (nome, tipo)
            VALUES (%s, %s)
            """,
            (nome, tipo)
        )

        conexao.commit()

        cursor.close()
        conexao.close()

        print("Produto cadastrado com sucesso!")
        break


# =========================================================
# LISTAR PRODUTOS
# =========================================================

def listar_produtos():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT * FROM produto;"
    )

    produtos = cursor.fetchall()

    if not produtos:
        print("Nenhum produto cadastrado.")

    else:
        print("\n=== PRODUTOS CADASTRADOS ===")

        for produto in produtos:
            print(
                f"ID: {produto[0]} | "
                f"Nome: {produto[1]} | "
                f"Tipo: {produto[2]}"
            )

    cursor.close()
    conexao.close()


# =========================================================
# ALTERAR PRODUTO
# =========================================================

def alterar_produto():

    nome = input(
        "Digite o nome do produto que deseja alterar: "
    ).strip()

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT * FROM produto WHERE nome = %s",
        (nome,)
    )

    produto = cursor.fetchone()

    if produto is None:
        print("Produto não encontrado.")

        cursor.close()
        conexao.close()

        return

    print("\nProduto encontrado:")
    print(f"Nome: {produto[1]}")
    print(f"Tipo: {produto[2]}")

    print("\nO que deseja alterar?")
    print("1 - Nome")
    print("2 - Tipo")
    print("3 - Nome e tipo")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        novo_nome = input(
            "Digite o novo nome: "
        ).strip()

        cursor.execute(
            """
            UPDATE produto
            SET nome = %s
            WHERE produto_id = %s
            """,
            (novo_nome, produto[0])
        )

    elif opcao == "2":

        novo_tipo = input(
            "Digite o novo tipo: "
        ).strip()

        cursor.execute(
            """
            UPDATE produto
            SET tipo = %s
            WHERE produto_id = %s
            """,
            (novo_tipo, produto[0])
        )

    elif opcao == "3":

        novo_nome = input(
            "Digite o novo nome: "
        ).strip()

        novo_tipo = input(
            "Digite o novo tipo: "
        ).strip()

        cursor.execute(
            """
            UPDATE produto
            SET nome = %s,
                tipo = %s
            WHERE produto_id = %s
            """,
            (novo_nome, novo_tipo, produto[0])
        )

    else:
        print("Opção inválida.")

        cursor.close()
        conexao.close()

        return

    conexao.commit()

    cursor.close()
    conexao.close()

    print("Produto alterado com sucesso!")


# =========================================================
# EXCLUIR PRODUTO
# =========================================================

def excluir_produto():

    nome = input(
        "Digite o nome do produto que deseja excluir: "
    ).strip()

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT * FROM produto WHERE nome = %s",
        (nome,)
    )

    produto = cursor.fetchone()

    if produto is None:
        print("Produto não encontrado.")

        cursor.close()
        conexao.close()

        return

    print("\nProduto encontrado:")
    print(f"Nome: {produto[1]}")
    print(f"Tipo: {produto[2]}")

    confirmacao = input(
        "Tem certeza que deseja excluir este produto? (S/N): "
    )

    if confirmacao.upper() == "S":

        cursor.execute(
            """
            DELETE FROM produto
            WHERE produto_id = %s
            """,
            (produto[0],)
        )

        conexao.commit()

        print("Produto excluído com sucesso!")

    else:
        print("Exclusão cancelada.")

    cursor.close()
    conexao.close()