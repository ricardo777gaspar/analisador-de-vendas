from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QComboBox,
    QDateEdit,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMessageBox
)

from PySide6.QtCore import (
    QDate,
    Qt,
    QRegularExpression
)

from PySide6.QtGui import QRegularExpressionValidator

from database import conectar


class Compras(QWidget):

    def __init__(self):
        super().__init__()

        self.compra_id = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        # ==========================================
        # TÍTULO
        # ==========================================

        titulo = QLabel("Gerenciamento de Compras")
        titulo.setObjectName("titulo_tela")

        layout.addWidget(titulo)

        # ==========================================
        # FORMULÁRIO
        # ==========================================

        formulario = QFormLayout()

        self.campo_produto = QComboBox()

        # QUANTIDADE: SOMENTE NÚMEROS INTEIROS

        self.campo_quantidade = QLineEdit()

        self.campo_quantidade.setPlaceholderText(
            "Informe a quantidade"
        )

        self.campo_quantidade.setMaxLength(10)

        expressao = QRegularExpression(
            "[1-9][0-9]{0,9}"
        )

        validador = QRegularExpressionValidator(
            expressao,
            self.campo_quantidade
        )

        self.campo_quantidade.setValidator(validador)

        # DATA DA COMPRA

        self.campo_data = QDateEdit()
        self.campo_data.setCalendarPopup(True)
        self.campo_data.setDisplayFormat("dd/MM/yyyy")
        self.campo_data.setDate(QDate.currentDate())

        formulario.addRow(
            "Produto:",
            self.campo_produto
        )

        formulario.addRow(
            "Quantidade:",
            self.campo_quantidade
        )

        formulario.addRow(
            "Data da compra:",
            self.campo_data
        )

        layout.addLayout(formulario)

        # ==========================================
        # BOTÕES
        # ==========================================

        layout_botoes = QHBoxLayout()

        botao_cadastrar = QPushButton("Cadastrar")
        botao_alterar = QPushButton("Alterar")
        botao_excluir = QPushButton("Excluir")
        botao_limpar = QPushButton("Limpar campos")

        botao_cadastrar.clicked.connect(
            self.cadastrar_compra
        )

        botao_alterar.clicked.connect(
            self.alterar_compra
        )

        botao_excluir.clicked.connect(
            self.excluir_compra
        )

        botao_limpar.clicked.connect(
            self.limpar_campos
        )

        layout_botoes.addWidget(botao_cadastrar)
        layout_botoes.addWidget(botao_alterar)
        layout_botoes.addWidget(botao_excluir)
        layout_botoes.addWidget(botao_limpar)

        layout.addLayout(layout_botoes)

        # ==========================================
        # PESQUISA
        # ==========================================

        self.campo_pesquisa = QLineEdit()

        self.campo_pesquisa.setPlaceholderText(
            "Pesquisar compras pelo nome do produto..."
        )

        self.campo_pesquisa.textChanged.connect(
            self.carregar_compras
        )

        layout.addWidget(self.campo_pesquisa)

        # ==========================================
        # TABELA
        # ==========================================

        self.tabela = QTableWidget()

        self.tabela.setColumnCount(4)

        self.tabela.setHorizontalHeaderLabels(
            ["ID", "Produto", "Quantidade", "Data"]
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
            self.selecionar_compra
        )

        layout.addWidget(self.tabela)

        # ==========================================
        # ESTILO VISUAL
        # ==========================================

        self.setStyleSheet("""
            QLineEdit, QComboBox, QDateEdit {
                background-color: white;
                color: #0F172A;
                border: 1px solid #CBD5E1;
                border-radius: 6px;
                padding: 10px;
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
    # VALIDAR QUANTIDADE
    # ==========================================

    def validar_quantidade(self):

        if not self.campo_quantidade.hasAcceptableInput():

            QMessageBox.warning(
                self,
                "Quantidade inválida",
                "Informe um número inteiro maior que zero."
            )

            return None

        quantidade = int(
            self.campo_quantidade.text()
        )

        if quantidade > 2147483647:

            QMessageBox.warning(
                self,
                "Quantidade inválida",
                "A quantidade excede o limite permitido."
            )

            return None

        return quantidade

    # ==========================================
    # CARREGAR PRODUTOS
    # ==========================================

    def carregar_produtos(self):

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        SELECT produto_id, nome
                        FROM produto
                        ORDER BY nome
                    """)

                    produtos = cursor.fetchall()

            self.campo_produto.clear()

            self.campo_produto.addItem(
                "Selecione um produto",
                None
            )

            for produto_id, nome in produtos:

                self.campo_produto.addItem(
                    nome,
                    produto_id
                )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # CADASTRAR COMPRA
    # ==========================================

    def cadastrar_compra(self):

        produto_id = self.campo_produto.currentData()

        if produto_id is None:

            QMessageBox.warning(
                self,
                "Atenção",
                "Selecione um produto."
            )

            return

        quantidade = self.validar_quantidade()

        if quantidade is None:
            return

        data = self.campo_data.date().toPython()

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        INSERT INTO compra (
                            produto_id,
                            quantidade_compra,
                            data_compra
                        )

                        VALUES (%s, %s, %s)

                    """, (
                        produto_id,
                        quantidade,
                        data
                    ))

            QMessageBox.information(
                self,
                "Sucesso",
                "Compra cadastrada com sucesso!"
            )

            self.carregar_compras()

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # LISTAR E PESQUISAR COMPRAS
    # ==========================================

    def carregar_compras(self):

        pesquisa = self.campo_pesquisa.text().strip()

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        SELECT
                            compra.compra_id,
                            produto.nome,
                            compra.quantidade_compra,
                            compra.data_compra,
                            compra.produto_id

                        FROM compra

                        JOIN produto
                            ON compra.produto_id =
                               produto.produto_id

                        WHERE produto.nome ILIKE %s

                        ORDER BY
                            compra.data_compra DESC,
                            compra.compra_id DESC

                    """, (f"%{pesquisa}%",))

                    compras = cursor.fetchall()

            self.limpar_campos()

            self.tabela.setRowCount(len(compras))

            for linha, compra in enumerate(compras):

                compra_id, nome, quantidade, data, produto_id = compra

                item_id = QTableWidgetItem(
                    str(compra_id)
                )

                item_id.setData(
                    Qt.ItemDataRole.UserRole,
                    produto_id
                )

                self.tabela.setItem(
                    linha,
                    0,
                    item_id
                )

                self.tabela.setItem(
                    linha,
                    1,
                    QTableWidgetItem(nome)
                )

                self.tabela.setItem(
                    linha,
                    2,
                    QTableWidgetItem(str(quantidade))
                )

                self.tabela.setItem(
                    linha,
                    3,
                    QTableWidgetItem(
                        data.strftime("%d/%m/%Y")
                    )
                )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # SELECIONAR COMPRA
    # ==========================================

    def selecionar_compra(self, linha, coluna):

        item_id = self.tabela.item(linha, 0)

        self.compra_id = int(item_id.text())

        produto_id = item_id.data(
            Qt.ItemDataRole.UserRole
        )

        quantidade = self.tabela.item(
            linha, 2
        ).text()

        data = self.tabela.item(
            linha, 3
        ).text()

        indice = self.campo_produto.findData(
            produto_id
        )

        self.campo_produto.setCurrentIndex(indice)

        self.campo_quantidade.setText(quantidade)

        self.campo_data.setDate(
            QDate.fromString(data, "dd/MM/yyyy")
        )

    # ==========================================
    # CONSULTAR ESTOQUE
    # ==========================================

    def consultar_estoque(self, cursor, produto_id):

        cursor.execute("""
            SELECT

                COALESCE(
                    (
                        SELECT SUM(quantidade_compra)
                        FROM compra
                        WHERE produto_id = %s
                    ), 0
                )

                -

                COALESCE(
                    (
                        SELECT SUM(quantidade_venda)
                        FROM venda
                        WHERE produto_id = %s
                    ), 0
                )

        """, (produto_id, produto_id))

        return cursor.fetchone()[0]

    # ==========================================
    # ALTERAR COMPRA
    # ==========================================

    def alterar_compra(self):

        if self.compra_id is None:

            QMessageBox.warning(
                self,
                "Atenção",
                "Selecione uma compra na tabela."
            )

            return

        novo_produto_id = self.campo_produto.currentData()

        if novo_produto_id is None:

            QMessageBox.warning(
                self,
                "Atenção",
                "Selecione um produto."
            )

            return

        nova_quantidade = self.validar_quantidade()

        if nova_quantidade is None:
            return

        nova_data = self.campo_data.date().toPython()

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        SELECT
                            produto_id,
                            quantidade_compra

                        FROM compra

                        WHERE compra_id = %s

                        FOR UPDATE

                    """, (self.compra_id,))

                    compra = cursor.fetchone()

                    if compra is None:

                        QMessageBox.warning(
                            self,
                            "Atenção",
                            "Compra não encontrada."
                        )

                        return

                    produto_antigo_id = compra[0]
                    quantidade_antiga = compra[1]

                    estoque_atual = self.consultar_estoque(
                        cursor,
                        produto_antigo_id
                    )

                    if produto_antigo_id == novo_produto_id:

                        estoque_resultante = (
                            estoque_atual
                            - quantidade_antiga
                            + nova_quantidade
                        )

                    else:

                        estoque_resultante = (
                            estoque_atual
                            - quantidade_antiga
                        )

                    if estoque_resultante < 0:

                        QMessageBox.warning(
                            self,
                            "Estoque insuficiente",
                            "A alteração deixaria o "
                            "estoque negativo."
                        )

                        return

                    cursor.execute("""
                        UPDATE compra

                        SET
                            produto_id = %s,
                            quantidade_compra = %s,
                            data_compra = %s

                        WHERE compra_id = %s

                    """, (
                        novo_produto_id,
                        nova_quantidade,
                        nova_data,
                        self.compra_id
                    ))

            QMessageBox.information(
                self,
                "Sucesso",
                "Compra alterada com sucesso!"
            )

            self.carregar_compras()

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # EXCLUIR COMPRA
    # ==========================================

    def excluir_compra(self):

        if self.compra_id is None:

            QMessageBox.warning(
                self,
                "Atenção",
                "Selecione uma compra na tabela."
            )

            return

        resposta = QMessageBox.question(
            self,
            "Confirmar exclusão",
            "Deseja realmente excluir esta compra?",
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
                        SELECT
                            produto_id,
                            quantidade_compra

                        FROM compra

                        WHERE compra_id = %s

                        FOR UPDATE

                    """, (self.compra_id,))

                    compra = cursor.fetchone()

                    if compra is None:

                        QMessageBox.warning(
                            self,
                            "Atenção",
                            "Compra não encontrada."
                        )

                        return

                    produto_id, quantidade = compra

                    estoque_atual = self.consultar_estoque(
                        cursor,
                        produto_id
                    )

                    if estoque_atual - quantidade < 0:

                        QMessageBox.warning(
                            self,
                            "Exclusão não permitida",
                            "A exclusão deixaria o "
                            "estoque negativo."
                        )

                        return

                    cursor.execute("""
                        DELETE FROM compra

                        WHERE compra_id = %s

                    """, (self.compra_id,))

            QMessageBox.information(
                self,
                "Sucesso",
                "Compra excluída com sucesso!"
            )

            self.carregar_compras()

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

        self.compra_id = None

        self.campo_produto.setCurrentIndex(0)

        self.campo_quantidade.clear()

        self.campo_data.setDate(
            QDate.currentDate()
        )

        self.tabela.clearSelection()