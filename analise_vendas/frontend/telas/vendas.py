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


class Vendas(QWidget):

    def __init__(self):
        super().__init__()

        self.venda_id = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        # ==========================================
        # TÍTULO
        # ==========================================

        titulo = QLabel("Gerenciamento de Vendas")
        titulo.setObjectName("titulo_tela")

        layout.addWidget(titulo)

        # ==========================================
        # FORMULÁRIO
        # ==========================================

        formulario = QFormLayout()

        self.campo_produto = QComboBox()

        # ESTOQUE DISPONÍVEL

        self.label_estoque = QLabel(
            "Estoque disponível: --"
        )

        self.label_estoque.setStyleSheet(
            "font-size: 14px; font-weight: bold;"
        )

        # QUANTIDADE: SOMENTE INTEIROS POSITIVOS

        self.campo_quantidade = QLineEdit()

        self.campo_quantidade.setPlaceholderText(
            "Informe a quantidade vendida"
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

        # DATA DA VENDA

        self.campo_data = QDateEdit()

        self.campo_data.setCalendarPopup(True)
        self.campo_data.setDisplayFormat("dd/MM/yyyy")
        self.campo_data.setDate(QDate.currentDate())

        formulario.addRow(
            "Produto:",
            self.campo_produto
        )

        formulario.addRow(
            "",
            self.label_estoque
        )

        formulario.addRow(
            "Quantidade:",
            self.campo_quantidade
        )

        formulario.addRow(
            "Data da venda:",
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
            self.cadastrar_venda
        )

        botao_alterar.clicked.connect(
            self.alterar_venda
        )

        botao_excluir.clicked.connect(
            self.excluir_venda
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
            "Pesquisar vendas pelo nome do produto..."
        )

        self.campo_pesquisa.textChanged.connect(
            self.carregar_vendas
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
            self.selecionar_venda
        )

        layout.addWidget(self.tabela)

        # ATUALIZAR ESTOQUE AO SELECIONAR PRODUTO

        self.campo_produto.currentIndexChanged.connect(
            self.atualizar_estoque
        )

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

            self.campo_produto.blockSignals(True)

            try:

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

            finally:

                self.campo_produto.blockSignals(False)

            self.atualizar_estoque()

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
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
    # EXIBIR ESTOQUE DISPONÍVEL
    # ==========================================

    def atualizar_estoque(self):

        produto_id = self.campo_produto.currentData()

        if produto_id is None:

            self.label_estoque.setText(
                "Estoque disponível: --"
            )

            self.label_estoque.setStyleSheet(
                "color: #64748B; font-weight: bold;"
            )

            return

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    estoque = self.consultar_estoque(
                        cursor,
                        produto_id
                    )

            self.label_estoque.setText(
                f"Estoque disponível: {estoque} unidades"
            )

            if estoque > 0:

                self.label_estoque.setStyleSheet(
                    "color: #15803D; font-weight: bold;"
                )

            else:

                self.label_estoque.setStyleSheet(
                    "color: #DC2626; font-weight: bold;"
                )

        except Exception as erro:

            self.label_estoque.setText(
                "Estoque indisponível"
            )

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # CADASTRAR VENDA
    # ==========================================

    def cadastrar_venda(self):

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

                    estoque = self.consultar_estoque(
                        cursor,
                        produto_id
                    )

                    if quantidade > estoque:

                        QMessageBox.warning(
                            self,
                            "Estoque insuficiente",
                            f"Estoque disponível: {estoque}\n"
                            f"Quantidade solicitada: {quantidade}"
                        )

                        return

                    cursor.execute("""
                        INSERT INTO venda (
                            produto_id,
                            quantidade_venda,
                            data_venda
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
                "Venda cadastrada com sucesso!"
            )

            self.carregar_vendas()

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # LISTAR E PESQUISAR VENDAS
    # ==========================================

    def carregar_vendas(self):

        pesquisa = self.campo_pesquisa.text().strip()

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        SELECT
                            venda.venda_id,
                            produto.nome,
                            venda.quantidade_venda,
                            venda.data_venda,
                            venda.produto_id

                        FROM venda

                        JOIN produto
                            ON venda.produto_id =
                               produto.produto_id

                        WHERE produto.nome ILIKE %s

                        ORDER BY
                            venda.data_venda DESC,
                            venda.venda_id DESC

                    """, (f"%{pesquisa}%",))

                    vendas = cursor.fetchall()

            self.limpar_campos()

            self.tabela.setRowCount(len(vendas))

            for linha, venda in enumerate(vendas):

                venda_id, nome, quantidade, data, produto_id = venda

                item_id = QTableWidgetItem(
                    str(venda_id)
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
    # SELECIONAR VENDA
    # ==========================================

    def selecionar_venda(self, linha, coluna):

        item_id = self.tabela.item(linha, 0)

        self.venda_id = int(item_id.text())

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
    # ALTERAR VENDA
    # ==========================================

    def alterar_venda(self):

        if self.venda_id is None:

            QMessageBox.warning(
                self,
                "Atenção",
                "Selecione uma venda na tabela."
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
                            quantidade_venda

                        FROM venda

                        WHERE venda_id = %s

                        FOR UPDATE

                    """, (self.venda_id,))

                    venda = cursor.fetchone()

                    if venda is None:

                        QMessageBox.warning(
                            self,
                            "Atenção",
                            "Venda não encontrada."
                        )

                        return

                    produto_antigo_id = venda[0]
                    quantidade_antiga = venda[1]

                    estoque_atual = self.consultar_estoque(
                        cursor,
                        novo_produto_id
                    )

                    # SE O PRODUTO CONTINUAR O MESMO,
                    # DEVOLVER VIRTUALMENTE A QUANTIDADE
                    # DA VENDA ANTERIOR AO ESTOQUE

                    if produto_antigo_id == novo_produto_id:

                        estoque_disponivel = (
                            estoque_atual
                            + quantidade_antiga
                        )

                    else:

                        estoque_disponivel = estoque_atual

                    if nova_quantidade > estoque_disponivel:

                        QMessageBox.warning(
                            self,
                            "Estoque insuficiente",
                            f"Quantidade máxima permitida: "
                            f"{estoque_disponivel}\n"
                            f"Quantidade solicitada: "
                            f"{nova_quantidade}"
                        )

                        return

                    cursor.execute("""
                        UPDATE venda

                        SET
                            produto_id = %s,
                            quantidade_venda = %s,
                            data_venda = %s

                        WHERE venda_id = %s

                    """, (
                        novo_produto_id,
                        nova_quantidade,
                        nova_data,
                        self.venda_id
                    ))

            QMessageBox.information(
                self,
                "Sucesso",
                "Venda alterada com sucesso!"
            )

            self.carregar_vendas()

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # EXCLUIR VENDA
    # ==========================================

    def excluir_venda(self):

        if self.venda_id is None:

            QMessageBox.warning(
                self,
                "Atenção",
                "Selecione uma venda na tabela."
            )

            return

        resposta = QMessageBox.question(
            self,
            "Confirmar exclusão",
            "Deseja realmente excluir esta venda?\n\n"
            "As unidades retornarão ao estoque.",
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
                        DELETE FROM venda

                        WHERE venda_id = %s

                    """, (self.venda_id,))

                    if cursor.rowcount == 0:

                        QMessageBox.warning(
                            self,
                            "Atenção",
                            "Venda não encontrada."
                        )

                        return

            QMessageBox.information(
                self,
                "Sucesso",
                "Venda excluída com sucesso!"
            )

            self.carregar_vendas()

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

        self.venda_id = None

        self.campo_produto.setCurrentIndex(0)

        self.campo_quantidade.clear()

        self.campo_data.setDate(
            QDate.currentDate()
        )

        self.tabela.clearSelection()

        self.label_estoque.setText(
            "Estoque disponível: --"
        )

        self.label_estoque.setStyleSheet(
            "color: #64748B; font-weight: bold;"
        )