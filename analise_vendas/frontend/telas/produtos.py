from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMessageBox
)

from psycopg.errors import (
    UniqueViolation,
    ForeignKeyViolation
)

from database import conectar


class Produtos(QWidget):

    def __init__(self):
        super().__init__()

        self.produto_id = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        # TÍTULO

        titulo = QLabel("Gerenciamento de Produtos")
        titulo.setObjectName("titulo_tela")

        layout.addWidget(titulo)

        # FORMULÁRIO

        formulario = QFormLayout()

        self.campo_nome = QLineEdit()
        self.campo_nome.setPlaceholderText("Nome do produto")
        self.campo_nome.setMaxLength(100)

        self.campo_tipo = QLineEdit()
        self.campo_tipo.setPlaceholderText("Tipo do produto")
        self.campo_tipo.setMaxLength(100)

        formulario.addRow("Nome:", self.campo_nome)
        formulario.addRow("Tipo:", self.campo_tipo)

        layout.addLayout(formulario)

        # BOTÕES

        layout_botoes = QHBoxLayout()

        botao_cadastrar = QPushButton("Cadastrar")
        botao_alterar = QPushButton("Alterar")
        botao_excluir = QPushButton("Excluir")
        botao_limpar = QPushButton("Limpar campos")

        botao_cadastrar.clicked.connect(
            self.cadastrar_produto
        )

        botao_alterar.clicked.connect(
            self.alterar_produto
        )

        botao_excluir.clicked.connect(
            self.excluir_produto
        )

        botao_limpar.clicked.connect(
            self.limpar_campos
        )

        layout_botoes.addWidget(botao_cadastrar)
        layout_botoes.addWidget(botao_alterar)
        layout_botoes.addWidget(botao_excluir)
        layout_botoes.addWidget(botao_limpar)

        layout.addLayout(layout_botoes)

        # PESQUISA

        self.campo_pesquisa = QLineEdit()

        self.campo_pesquisa.setPlaceholderText(
            "Pesquisar produto pelo nome..."
        )

        self.campo_pesquisa.textChanged.connect(
            self.carregar_produtos
        )

        layout.addWidget(self.campo_pesquisa)

        # TABELA

        self.tabela = QTableWidget()

        self.tabela.setColumnCount(3)

        self.tabela.setHorizontalHeaderLabels(
            ["ID", "Nome", "Tipo"]
        )

        self.tabela.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.tabela.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.tabela.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.tabela.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )

        self.tabela.verticalHeader().setVisible(False)

        self.tabela.setAlternatingRowColors(True)

        self.tabela.cellClicked.connect(
            self.selecionar_produto
        )

        layout.addWidget(self.tabela)

        # ESTILO VISUAL

        self.setStyleSheet("""
            QLineEdit {
                background-color: white;
                color: #0F172A;
                border: 1px solid #CBD5E1;
                border-radius: 6px;
                padding: 12px;
                font-size: 14px;
            }

            QLineEdit:focus {
                border: 1px solid #2563EB;
            }

            QTableWidget {
                background-color: white;
                alternate-background-color: #F8FAFC;
                color: #0F172A;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                font-size: 14px;
                selection-background-color: #DBEAFE;
                selection-color: #0F172A;
            }

            QHeaderView::section {
                background-color: #1E293B;
                color: white;
                padding: 12px;
                border: none;
            }
        """)

    # ==========================================
    # CADASTRAR PRODUTO
    # ==========================================

    def cadastrar_produto(self):

        nome = self.campo_nome.text().strip()
        tipo = self.campo_tipo.text().strip()

        if not nome or not tipo:

            QMessageBox.warning(
                self,
                "Atenção",
                "Preencha todos os campos."
            )

            return

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        INSERT INTO produto (nome, tipo)
                        VALUES (%s, %s)
                    """, (nome, tipo))

            QMessageBox.information(
                self,
                "Sucesso",
                "Produto cadastrado com sucesso!"
            )

            self.limpar_campos()
            self.carregar_produtos()

        except UniqueViolation:

            QMessageBox.warning(
                self,
                "Produto duplicado",
                "Já existe um produto com esse nome."
            )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # LISTAR E PESQUISAR PRODUTOS
    # ==========================================

    def carregar_produtos(self):

        pesquisa = self.campo_pesquisa.text().strip()

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        SELECT
                            produto_id,
                            nome,
                            tipo

                        FROM produto

                        WHERE nome ILIKE %s

                        ORDER BY nome
                    """, (f"%{pesquisa}%",))

                    produtos = cursor.fetchall()

            self.limpar_campos()

            self.tabela.setRowCount(len(produtos))

            for linha, produto in enumerate(produtos):

                for coluna, valor in enumerate(produto):

                    self.tabela.setItem(
                        linha,
                        coluna,
                        QTableWidgetItem(str(valor))
                    )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # SELECIONAR PRODUTO
    # ==========================================

    def selecionar_produto(self, linha, coluna):

        self.produto_id = int(
            self.tabela.item(linha, 0).text()
        )

        nome = self.tabela.item(linha, 1).text()

        tipo = self.tabela.item(linha, 2).text()

        self.campo_nome.setText(nome)

        self.campo_tipo.setText(tipo)

    # ==========================================
    # ALTERAR PRODUTO
    # ==========================================

    def alterar_produto(self):

        if self.produto_id is None:

            QMessageBox.warning(
                self,
                "Atenção",
                "Selecione um produto na tabela."
            )

            return

        nome = self.campo_nome.text().strip()
        tipo = self.campo_tipo.text().strip()

        if not nome or not tipo:

            QMessageBox.warning(
                self,
                "Atenção",
                "Preencha todos os campos."
            )

            return

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        UPDATE produto

                        SET nome = %s,
                            tipo = %s

                        WHERE produto_id = %s
                    """, (
                        nome,
                        tipo,
                        self.produto_id
                    ))

            QMessageBox.information(
                self,
                "Sucesso",
                "Produto alterado com sucesso!"
            )

            self.limpar_campos()
            self.carregar_produtos()

        except UniqueViolation:

            QMessageBox.warning(
                self,
                "Produto duplicado",
                "Já existe um produto com esse nome."
            )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # EXCLUIR PRODUTO
    # ==========================================

    def excluir_produto(self):

        if self.produto_id is None:

            QMessageBox.warning(
                self,
                "Atenção",
                "Selecione um produto na tabela."
            )

            return

        resposta = QMessageBox.question(
            self,
            "Confirmar exclusão",
            "Deseja realmente excluir este produto?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if resposta != QMessageBox.StandardButton.Yes:
            return

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        DELETE FROM produto

                        WHERE produto_id = %s
                    """, (self.produto_id,))

            QMessageBox.information(
                self,
                "Sucesso",
                "Produto excluído com sucesso!"
            )

            self.limpar_campos()
            self.carregar_produtos()

        except ForeignKeyViolation:

            QMessageBox.warning(
                self,
                "Exclusão não permitida",
                "Este produto possui compras ou vendas "
                "vinculadas e não pode ser excluído."
            )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # LIMPAR CAMPOS
    # ==========================================

    def limpar_campos(self):

        self.produto_id = None

        self.campo_nome.clear()
        self.campo_tipo.clear()

        self.tabela.clearSelection()