from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMessageBox
)

from database import conectar


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # TÍTULO

        titulo = QLabel("Dashboard")
        titulo.setObjectName("titulo_tela")

        subtitulo = QLabel("Visão geral do sistema")

        layout.addWidget(titulo)
        layout.addWidget(subtitulo)

        # INDICADORES

        layout_indicadores = QHBoxLayout()

        card_produtos, self.total_produtos = self.criar_card(
            "Produtos cadastrados"
        )

        card_compras, self.total_compras = self.criar_card(
            "Unidades compradas"
        )

        card_vendas, self.total_vendas = self.criar_card(
            "Unidades vendidas"
        )

        card_estoque, self.total_estoque = self.criar_card(
            "Estoque atual"
        )

        layout_indicadores.addWidget(card_produtos)
        layout_indicadores.addWidget(card_compras)
        layout_indicadores.addWidget(card_vendas)
        layout_indicadores.addWidget(card_estoque)

        layout.addLayout(layout_indicadores)

        # TABELA DE PRODUTOS MAIS VENDIDOS

        titulo_tabela = QLabel("Produtos mais vendidos")

        titulo_tabela.setStyleSheet(
            "font-size: 20px; font-weight: bold;"
        )

        layout.addWidget(titulo_tabela)

        self.tabela = QTableWidget()

        self.tabela.setColumnCount(3)

        self.tabela.setHorizontalHeaderLabels(
            ["Produto", "Tipo", "Quantidade vendida"]
        )

        self.tabela.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.tabela.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.tabela.verticalHeader().setVisible(False)

        self.tabela.setAlternatingRowColors(True)

        layout.addWidget(self.tabela)

        # BOTÃO ATUALIZAR

        botao_atualizar = QPushButton("Atualizar dados")

        botao_atualizar.clicked.connect(
            self.carregar_dados
        )

        layout.addWidget(botao_atualizar)

        # ESTILO VISUAL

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

            QLabel#card_valor {
                color: #2563EB;
                font-size: 32px;
                font-weight: bold;
            }

            QTableWidget {
                background-color: white;
                alternate-background-color: #F8FAFC;
                color: #0F172A;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                font-size: 14px;
            }

            QHeaderView::section {
                background-color: #1E293B;
                color: white;
                padding: 12px;
                border: none;
            }
        """)

    # CRIAR CARD

    def criar_card(self, titulo):

        card = QFrame()
        card.setObjectName("card")

        layout = QVBoxLayout(card)

        layout.setContentsMargins(20, 20, 20, 20)

        label_titulo = QLabel(titulo)
        label_titulo.setObjectName("card_titulo")

        label_valor = QLabel("0")
        label_valor.setObjectName("card_valor")

        layout.addWidget(label_titulo)
        layout.addWidget(label_valor)

        return card, label_valor

    # BUSCAR DADOS DO POSTGRESQL

    def carregar_dados(self):

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        SELECT COUNT(*)
                        FROM produto
                    """)

                    produtos = cursor.fetchone()[0]

                    cursor.execute("""
                        SELECT COALESCE(
                            SUM(quantidade_compra), 0
                        )
                        FROM compra
                    """)

                    compras = cursor.fetchone()[0]

                    cursor.execute("""
                        SELECT COALESCE(
                            SUM(quantidade_venda), 0
                        )
                        FROM venda
                    """)

                    vendas = cursor.fetchone()[0]

                    estoque = compras - vendas

                    # ATUALIZAR INDICADORES

                    self.total_produtos.setText(str(produtos))
                    self.total_compras.setText(str(compras))
                    self.total_vendas.setText(str(vendas))
                    self.total_estoque.setText(str(estoque))

                    # PRODUTOS MAIS VENDIDOS

                    cursor.execute("""
                        SELECT
                            produto.nome,
                            produto.tipo,
                            SUM(venda.quantidade_venda)
                                AS total_vendido

                        FROM venda

                        JOIN produto
                            ON venda.produto_id =
                               produto.produto_id

                        GROUP BY
                            produto.produto_id,
                            produto.nome,
                            produto.tipo

                        ORDER BY total_vendido DESC
                    """)

                    resultados = cursor.fetchall()

                    self.tabela.setRowCount(len(resultados))

                    for linha, resultado in enumerate(resultados):

                        for coluna, valor in enumerate(resultado):

                            self.tabela.setItem(
                                linha,
                                coluna,
                                QTableWidgetItem(str(valor))
                            )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro de conexão",
                f"Não foi possível carregar os dados:\n{erro}"
            )