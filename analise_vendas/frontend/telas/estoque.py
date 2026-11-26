from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QComboBox,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QFrame,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMessageBox
)

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

from database import conectar


class Estoque(QWidget):

    # LIMITE PARA CLASSIFICAR ESTOQUE BAIXO

    LIMITE_ESTOQUE_BAIXO = 10

    def __init__(self):
        super().__init__()

        self.dados_estoque = []

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        # ==========================================
        # TÍTULO
        # ==========================================

        titulo = QLabel("Controle de Estoque")
        titulo.setObjectName("titulo_tela")

        layout.addWidget(titulo)

        subtitulo = QLabel(
            "Acompanhamento das movimentações "
            "e disponibilidade de produtos."
        )

        layout.addWidget(subtitulo)

        # ==========================================
        # INDICADORES
        # ==========================================

        layout_indicadores = QHBoxLayout()

        card_total, self.total_estoque = self.criar_card(
            "Total em estoque",
            "#2563EB"
        )

        card_produtos, self.total_produtos = self.criar_card(
            "Produtos cadastrados",
            "#2563EB"
        )

        card_baixo, self.total_baixo = self.criar_card(
            "Estoque baixo",
            "#B45309"
        )

        card_zerado, self.total_zerado = self.criar_card(
            "Estoque zerado",
            "#DC2626"
        )

        layout_indicadores.addWidget(card_total)
        layout_indicadores.addWidget(card_produtos)
        layout_indicadores.addWidget(card_baixo)
        layout_indicadores.addWidget(card_zerado)

        layout.addLayout(layout_indicadores)

        # ==========================================
        # FILTROS
        # ==========================================

        formulario = QFormLayout()

        self.campo_pesquisa = QLineEdit()

        self.campo_pesquisa.setPlaceholderText(
            "Pesquisar produto pelo nome..."
        )

        self.campo_tipo = QComboBox()

        self.campo_tipo.addItem(
            "Todos os tipos",
            None
        )

        self.campo_situacao = QComboBox()

        self.campo_situacao.addItems([
            "Todas as situações",
            "Disponível",
            "Estoque baixo",
            "Estoque zerado",
            "Estoque negativo"
        ])

        self.campo_ordenacao = QComboBox()

        self.campo_ordenacao.addItems([
            "Maior estoque",
            "Menor estoque",
            "Nome do produto (A-Z)",
            "Nome do produto (Z-A)",
            "Mais vendidos",
            "Menos vendidos"
        ])

        formulario.addRow(
            "Pesquisar:",
            self.campo_pesquisa
        )

        formulario.addRow(
            "Tipo de produto:",
            self.campo_tipo
        )

        formulario.addRow(
            "Situação:",
            self.campo_situacao
        )

        formulario.addRow(
            "Ordenação:",
            self.campo_ordenacao
        )

        layout.addLayout(formulario)

        # ==========================================
        # TABELA
        # ==========================================

        self.tabela = QTableWidget()

        self.tabela.setColumnCount(7)

        self.tabela.setHorizontalHeaderLabels([
            "ID",
            "Produto",
            "Tipo",
            "Comprados",
            "Vendidos",
            "Estoque atual",
            "Situação"
        ])

        self.tabela.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.tabela.horizontalHeader().setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.ResizeToContents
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

        layout.addWidget(self.tabela, 1)

        # ==========================================
        # TOTAL DE REGISTROS EXIBIDOS
        # ==========================================

        self.label_registros = QLabel(
            "Produtos exibidos: 0"
        )

        layout.addWidget(self.label_registros)

        # ==========================================
        # BOTÕES
        # ==========================================

        layout_botoes = QHBoxLayout()

        botao_atualizar = QPushButton(
            "Atualizar estoque"
        )

        botao_limpar = QPushButton(
            "Limpar filtros"
        )

        botao_atualizar.clicked.connect(
            self.carregar_estoque
        )

        botao_limpar.clicked.connect(
            self.limpar_filtros
        )

        layout_botoes.addWidget(botao_atualizar)
        layout_botoes.addWidget(botao_limpar)

        layout.addLayout(layout_botoes)

        # ==========================================
        # CONECTAR FILTROS
        # ==========================================

        self.campo_pesquisa.textChanged.connect(
            self.aplicar_filtros
        )

        self.campo_tipo.currentIndexChanged.connect(
            self.aplicar_filtros
        )

        self.campo_situacao.currentIndexChanged.connect(
            self.aplicar_filtros
        )

        self.campo_ordenacao.currentIndexChanged.connect(
            self.aplicar_filtros
        )

        # ==========================================
        # ESTILO VISUAL
        # ==========================================

        self.setStyleSheet("""
            QFrame#card {
                background-color: white;
                border: 1px solid #E2E8F0;
                border-radius: 12px;
            }

            QLabel#card_titulo {
                color: #64748B;
                font-size: 14px;
            }

            QLineEdit, QComboBox {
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
    # CRIAR CARD
    # ==========================================

    def criar_card(self, titulo, cor):

        card = QFrame()
        card.setObjectName("card")

        layout = QVBoxLayout(card)

        layout.setContentsMargins(15, 15, 15, 15)

        label_titulo = QLabel(titulo)

        label_titulo.setObjectName("card_titulo")

        label_titulo.setWordWrap(True)

        label_valor = QLabel("0")

        label_valor.setStyleSheet(
            f"color: {cor};"
            "font-size: 30px;"
            "font-weight: bold;"
        )

        layout.addWidget(label_titulo)
        layout.addWidget(label_valor)

        return card, label_valor

    # ==========================================
    # CARREGAR ESTOQUE DO BANCO
    # ==========================================

    def carregar_estoque(self):

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        SELECT
                            p.produto_id,
                            p.nome,
                            p.tipo,

                            COALESCE(
                                c.total_comprado, 0
                            ) AS total_comprado,

                            COALESCE(
                                v.total_vendido, 0
                            ) AS total_vendido,

                            COALESCE(
                                c.total_comprado, 0
                            )

                            -

                            COALESCE(
                                v.total_vendido, 0
                            ) AS estoque_atual

                        FROM produto p

                        LEFT JOIN (

                            SELECT
                                produto_id,

                                SUM(quantidade_compra)
                                    AS total_comprado

                            FROM compra

                            GROUP BY produto_id

                        ) c

                            ON p.produto_id = c.produto_id

                        LEFT JOIN (

                            SELECT
                                produto_id,

                                SUM(quantidade_venda)
                                    AS total_vendido

                            FROM venda

                            GROUP BY produto_id

                        ) v

                            ON p.produto_id = v.produto_id

                        ORDER BY p.nome
                    """)

                    self.dados_estoque = cursor.fetchall()

            self.atualizar_indicadores()

            self.carregar_tipos()

            self.aplicar_filtros()

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                f"Não foi possível carregar o estoque:\n{erro}"
            )

    # ==========================================
    # ATUALIZAR INDICADORES
    # ==========================================

    def atualizar_indicadores(self):

        total_produtos = len(
            self.dados_estoque
        )

        total_estoque = sum(
            produto[5]
            for produto in self.dados_estoque
        )

        estoque_baixo = sum(
            1
            for produto in self.dados_estoque
            if 0 < produto[5] <= self.LIMITE_ESTOQUE_BAIXO
        )

        estoque_zerado = sum(
            1
            for produto in self.dados_estoque
            if produto[5] == 0
        )

        self.total_produtos.setText(
            str(total_produtos)
        )

        self.total_estoque.setText(
            str(total_estoque)
        )

        self.total_baixo.setText(
            str(estoque_baixo)
        )

        self.total_zerado.setText(
            str(estoque_zerado)
        )

    # ==========================================
    # CARREGAR TIPOS DE PRODUTOS
    # ==========================================

    def carregar_tipos(self):

        tipo_anterior = self.campo_tipo.currentData()

        tipos = sorted({
            produto[2]
            for produto in self.dados_estoque
        })

        self.campo_tipo.blockSignals(True)

        try:

            self.campo_tipo.clear()

            self.campo_tipo.addItem(
                "Todos os tipos",
                None
            )

            for tipo in tipos:

                self.campo_tipo.addItem(
                    tipo,
                    tipo
                )

            indice = self.campo_tipo.findData(
                tipo_anterior
            )

            self.campo_tipo.setCurrentIndex(
                max(0, indice)
            )

        finally:

            self.campo_tipo.blockSignals(False)

    # ==========================================
    # CLASSIFICAR SITUAÇÃO DO ESTOQUE
    # ==========================================

    def classificar_estoque(self, quantidade):

        if quantidade < 0:

            return "Estoque negativo", "#DC2626"

        elif quantidade == 0:

            return "Estoque zerado", "#DC2626"

        elif quantidade <= self.LIMITE_ESTOQUE_BAIXO:

            return "Estoque baixo", "#B45309"

        else:

            return "Disponível", "#15803D"

    # ==========================================
    # APLICAR FILTROS
    # ==========================================

    def aplicar_filtros(self):

        pesquisa = (
            self.campo_pesquisa.text()
            .strip()
            .casefold()
        )

        tipo = self.campo_tipo.currentData()

        situacao = self.campo_situacao.currentText()

        ordenacao = self.campo_ordenacao.currentIndex()

        resultados = []

        for produto in self.dados_estoque:

            produto_id = produto[0]
            nome = produto[1]
            tipo_produto = produto[2]
            estoque = produto[5]

            situacao_produto, cor = (
                self.classificar_estoque(estoque)
            )

            # FILTRAR POR NOME

            if pesquisa not in nome.casefold():

                continue

            # FILTRAR POR TIPO

            if tipo is not None and tipo != tipo_produto:

                continue

            # FILTRAR POR SITUAÇÃO

            if situacao != "Todas as situações":

                if situacao != situacao_produto:

                    continue

            resultados.append(produto)

        # ==========================================
        # ORDENAÇÃO
        # ==========================================

        if ordenacao == 0:

            resultados.sort(
                key=lambda produto: produto[5],
                reverse=True
            )

        elif ordenacao == 1:

            resultados.sort(
                key=lambda produto: produto[5]
            )

        elif ordenacao == 2:

            resultados.sort(
                key=lambda produto: produto[1].casefold()
            )

        elif ordenacao == 3:

            resultados.sort(
                key=lambda produto: produto[1].casefold(),
                reverse=True
            )

        elif ordenacao == 4:

            resultados.sort(
                key=lambda produto: produto[4],
                reverse=True
            )

        elif ordenacao == 5:

            resultados.sort(
                key=lambda produto: produto[4]
            )

        self.preencher_tabela(resultados)

    # ==========================================
    # PREENCHER TABELA
    # ==========================================

    def preencher_tabela(self, resultados):

        self.tabela.setRowCount(
            len(resultados)
        )

        for linha, produto in enumerate(resultados):

            (
                produto_id,
                nome,
                tipo,
                comprado,
                vendido,
                estoque
            ) = produto

            situacao, cor = self.classificar_estoque(
                estoque
            )

            valores = [
                produto_id,
                nome,
                tipo,
                comprado,
                vendido,
                estoque,
                situacao
            ]

            for coluna, valor in enumerate(valores):

                item = QTableWidgetItem(
                    str(valor)
                )

                # CENTRALIZAR COLUNAS NUMÉRICAS

                if coluna in [0, 3, 4, 5]:

                    item.setTextAlignment(
                        Qt.AlignmentFlag.AlignCenter
                    )

                # DESTACAR ESTOQUE E SITUAÇÃO

                if coluna in [5, 6]:

                    item.setForeground(
                        QColor(cor)
                    )

                    fonte = item.font()

                    fonte.setBold(True)

                    item.setFont(fonte)

                self.tabela.setItem(
                    linha,
                    coluna,
                    item
                )

        self.label_registros.setText(
            f"Produtos exibidos: {len(resultados)}"
        )

    # ==========================================
    # LIMPAR FILTROS
    # ==========================================

    def limpar_filtros(self):

        self.campo_pesquisa.clear()

        self.campo_tipo.setCurrentIndex(0)

        self.campo_situacao.setCurrentIndex(0)

        self.campo_ordenacao.setCurrentIndex(0)

        self.aplicar_filtros()