from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QComboBox,
    QDateEdit,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMessageBox,
    QTabWidget
)

from PySide6.QtCore import QDate

from matplotlib.figure import Figure

from matplotlib.backends.backend_qtagg import (
    FigureCanvasQTAgg
)

from database import conectar


class Analises(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        # ==========================================
        # TÍTULO
        # ==========================================

        titulo = QLabel("Análise de Vendas")
        titulo.setObjectName("titulo_tela")

        layout.addWidget(titulo)

        # ==========================================
        # ABAS DE NAVEGAÇÃO
        # ==========================================

        self.abas = QTabWidget()

        self.abas.addTab(
            self.criar_aba_periodo(),
            "Vendas por período"
        )

        self.abas.addTab(
            self.criar_aba_comparacao(),
            "Comparar períodos"
        )

        layout.addWidget(self.abas)

        # ==========================================
        # ESTILO VISUAL
        # ==========================================

        self.setStyleSheet("""
            QComboBox, QDateEdit {
                background-color: white;
                color: #0F172A;
                border: 1px solid #CBD5E1;
                border-radius: 6px;
                padding: 8px;
                font-size: 14px;
            }

            QTableWidget {
                background-color: white;
                alternate-background-color: #F8FAFC;
                color: #0F172A;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                font-size: 13px;
            }

            QHeaderView::section {
                background-color: #1E293B;
                color: white;
                padding: 10px;
                border: none;
            }

            QTabWidget::pane {
                border: 1px solid #CBD5E1;
                background-color: #F1F5F9;
            }

            QTabBar::tab {
                background-color: #E2E8F0;
                color: #0F172A;
                padding: 12px 20px;
                font-size: 14px;
            }

            QTabBar::tab:selected {
                background-color: #2563EB;
                color: white;
            }

            QLabel#indicador {
                color: #2563EB;
                font-size: 18px;
                font-weight: bold;
            }
        """)

    # ==========================================
    # CRIAR CAMPO DE DATA
    # ==========================================

    def criar_campo_data(self, data):

        campo = QDateEdit()

        campo.setCalendarPopup(True)
        campo.setDisplayFormat("dd/MM/yyyy")
        campo.setDate(data)

        return campo

    # ==========================================
    # CRIAR TABELA
    # ==========================================

    def criar_tabela(self, colunas):

        tabela = QTableWidget()

        tabela.setColumnCount(len(colunas))

        tabela.setHorizontalHeaderLabels(colunas)

        tabela.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        tabela.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        tabela.verticalHeader().setVisible(False)

        tabela.setAlternatingRowColors(True)

        return tabela

    # ==========================================
    # CRIAR ABA DE VENDAS POR PERÍODO
    # ==========================================

    def criar_aba_periodo(self):

        aba = QWidget()

        layout = QVBoxLayout(aba)

        layout.setSpacing(10)

        formulario = QFormLayout()

        hoje = QDate.currentDate()

        primeiro_dia = QDate(
            hoje.year(),
            hoje.month(),
            1
        )

        self.data_inicial = self.criar_campo_data(
            primeiro_dia
        )

        self.data_final = self.criar_campo_data(
            hoje
        )

        self.tipo_periodo = QComboBox()

        self.tipo_periodo.addItem(
            "Todos os tipos",
            None
        )

        self.ordenacao_periodo = QComboBox()

        self.ordenacao_periodo.addItems([
            "Mais vendidos",
            "Menos vendidos"
        ])

        formulario.addRow(
            "Data inicial:",
            self.data_inicial
        )

        formulario.addRow(
            "Data final:",
            self.data_final
        )

        formulario.addRow(
            "Tipo de produto:",
            self.tipo_periodo
        )

        formulario.addRow(
            "Ordenação:",
            self.ordenacao_periodo
        )

        layout.addLayout(formulario)

        # BOTÃO ANALISAR

        botao_analisar = QPushButton(
            "Gerar análise"
        )

        botao_analisar.clicked.connect(
            self.analisar_periodo
        )

        layout.addWidget(botao_analisar)

        # INDICADORES

        self.indicador_periodo = QLabel(
            "Total vendido: 0 | Produtos distintos: 0"
        )

        self.indicador_periodo.setObjectName(
            "indicador"
        )

        layout.addWidget(self.indicador_periodo)

        # GRÁFICO

        self.figura_periodo = Figure(
            figsize=(8, 3)
        )

        self.canvas_periodo = FigureCanvasQTAgg(
            self.figura_periodo
        )

        self.canvas_periodo.setMinimumHeight(200)

        layout.addWidget(self.canvas_periodo, 2)

        # TABELA

        self.tabela_periodo = self.criar_tabela([
            "Produto",
            "Tipo",
            "Quantidade",
            "Participação"
        ])

        layout.addWidget(self.tabela_periodo, 1)

        return aba

    # ==========================================
    # CRIAR ABA DE COMPARAÇÃO
    # ==========================================

    def criar_aba_comparacao(self):

        aba = QWidget()

        layout = QVBoxLayout(aba)

        layout.setSpacing(10)

        hoje = QDate.currentDate()

        primeiro_dia = QDate(
            hoje.year(),
            hoje.month(),
            1
        )

        # PERÍODO 1

        formulario_1 = QFormLayout()

        self.periodo1_inicio = self.criar_campo_data(
            primeiro_dia.addMonths(-1)
        )

        self.periodo1_fim = self.criar_campo_data(
            primeiro_dia.addDays(-1)
        )

        formulario_1.addRow(
            "Período 1 - Início:",
            self.periodo1_inicio
        )

        formulario_1.addRow(
            "Período 1 - Fim:",
            self.periodo1_fim
        )

        # PERÍODO 2

        formulario_2 = QFormLayout()

        self.periodo2_inicio = self.criar_campo_data(
            primeiro_dia
        )

        self.periodo2_fim = self.criar_campo_data(
            hoje
        )

        formulario_2.addRow(
            "Período 2 - Início:",
            self.periodo2_inicio
        )

        formulario_2.addRow(
            "Período 2 - Fim:",
            self.periodo2_fim
        )

        layout_datas = QHBoxLayout()

        layout_datas.addLayout(formulario_1)
        layout_datas.addLayout(formulario_2)

        layout.addLayout(layout_datas)

        # FILTROS

        formulario_filtros = QFormLayout()

        self.tipo_comparacao = QComboBox()

        self.tipo_comparacao.addItem(
            "Todos os tipos",
            None
        )

        self.ordenacao_comparacao = QComboBox()

        self.ordenacao_comparacao.addItems([
            "Mais vendidos - Período 1",
            "Menos vendidos - Período 1",
            "Mais vendidos - Período 2",
            "Menos vendidos - Período 2",
            "Maior crescimento em unidades",
            "Maior queda em unidades"
        ])

        formulario_filtros.addRow(
            "Tipo de produto:",
            self.tipo_comparacao
        )

        formulario_filtros.addRow(
            "Ordenação:",
            self.ordenacao_comparacao
        )

        layout.addLayout(formulario_filtros)

        # BOTÃO COMPARAR

        botao_comparar = QPushButton(
            "Comparar períodos"
        )

        botao_comparar.clicked.connect(
            self.comparar_periodos
        )

        layout.addWidget(botao_comparar)

        # INDICADORES

        self.indicador_comparacao = QLabel(
            "Período 1: 0 | Período 2: 0 | Variação: --"
        )

        self.indicador_comparacao.setObjectName(
            "indicador"
        )

        self.indicador_comparacao.setWordWrap(True)

        layout.addWidget(
            self.indicador_comparacao
        )

        # GRÁFICO

        self.figura_comparacao = Figure(
            figsize=(8, 3)
        )

        self.canvas_comparacao = FigureCanvasQTAgg(
            self.figura_comparacao
        )

        self.canvas_comparacao.setMinimumHeight(200)

        layout.addWidget(
            self.canvas_comparacao,
            2
        )

        # TABELA

        self.tabela_comparacao = self.criar_tabela([
            "Produto",
            "Tipo",
            "Período 1",
            "Período 2",
            "Diferença",
            "Variação %"
        ])

        layout.addWidget(
            self.tabela_comparacao,
            1
        )

        return aba

    # ==========================================
    # CARREGAR TIPOS DE PRODUTOS
    # ==========================================

    def carregar_tipos(self):

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    cursor.execute("""
                        SELECT DISTINCT tipo

                        FROM produto

                        ORDER BY tipo
                    """)

                    tipos = cursor.fetchall()

            campos = [
                self.tipo_periodo,
                self.tipo_comparacao
            ]

            for campo in campos:

                tipo_anterior = campo.currentData()

                campo.clear()

                campo.addItem(
                    "Todos os tipos",
                    None
                )

                for tipo in tipos:

                    campo.addItem(
                        tipo[0],
                        tipo[0]
                    )

                indice = campo.findData(
                    tipo_anterior
                )

                campo.setCurrentIndex(
                    max(0, indice)
                )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # VALIDAR PERÍODO
    # ==========================================

    def validar_periodo(self, inicio, fim):

        if inicio > fim:

            QMessageBox.warning(
                self,
                "Período inválido",
                "A data inicial não pode ser "
                "posterior à data final."
            )

            return False

        return True

    # ==========================================
    # ANALISAR VENDAS POR PERÍODO
    # ==========================================

    def analisar_periodo(self):

        inicio = self.data_inicial.date().toPython()

        fim = self.data_final.date().toPython()

        if not self.validar_periodo(inicio, fim):
            return

        tipo = self.tipo_periodo.currentData()

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    consulta = """
                        SELECT
                            produto.nome,
                            produto.tipo,
                            SUM(venda.quantidade_venda)

                        FROM venda

                        JOIN produto
                            ON venda.produto_id =
                               produto.produto_id

                        WHERE venda.data_venda
                            BETWEEN %s AND %s
                    """

                    parametros = [inicio, fim]

                    if tipo is not None:

                        consulta += """
                            AND produto.tipo = %s
                        """

                        parametros.append(tipo)

                    consulta += """
                        GROUP BY
                            produto.produto_id,
                            produto.nome,
                            produto.tipo
                    """

                    cursor.execute(
                        consulta,
                        parametros
                    )

                    resultados = cursor.fetchall()

            # ORDENAÇÃO

            decrescente = (
                self.ordenacao_periodo.currentIndex() == 0
            )

            resultados.sort(
                key=lambda item: item[2],
                reverse=decrescente
            )

            # INDICADORES

            total = sum(
                item[2] for item in resultados
            )

            self.indicador_periodo.setText(
                f"Total vendido: {total} unidades | "
                f"Produtos distintos: {len(resultados)}"
            )

            # PREENCHER TABELA

            self.tabela_periodo.setRowCount(
                len(resultados)
            )

            for linha, resultado in enumerate(resultados):

                nome, tipo, quantidade = resultado

                participacao = (
                    quantidade / total * 100
                    if total > 0
                    else 0
                )

                valores = [
                    nome,
                    tipo,
                    quantidade,
                    f"{participacao:.2f}%"
                ]

                for coluna, valor in enumerate(valores):

                    self.tabela_periodo.setItem(
                        linha,
                        coluna,
                        QTableWidgetItem(str(valor))
                    )

            # GERAR GRÁFICO

            self.gerar_grafico_periodo(
                resultados
            )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # GRÁFICO DE VENDAS POR PERÍODO
    # ==========================================

    def gerar_grafico_periodo(self, resultados):

        self.figura_periodo.clear()

        eixo = self.figura_periodo.add_subplot(111)

        if not resultados:

            eixo.text(
                0.5,
                0.5,
                "Nenhuma venda encontrada no período.",
                ha="center",
                va="center"
            )

            eixo.set_axis_off()

        else:

            # EXIBIR ATÉ 15 PRODUTOS NO GRÁFICO

            dados = resultados[:15]

            nomes = [
                item[0] for item in dados
            ]

            quantidades = [
                item[2] for item in dados
            ]

            barras = eixo.bar(
                nomes,
                quantidades,
                color="#2563EB"
            )

            eixo.set_title(
                "Quantidade vendida por produto"
            )

            eixo.set_ylabel(
                "Unidades vendidas"
            )

            eixo.tick_params(
                axis="x",
                labelrotation=30
            )

            eixo.bar_label(
                barras,
                padding=3
            )

            eixo.margins(y=0.15)

            eixo.grid(
                axis="y",
                alpha=0.2
            )

        self.figura_periodo.tight_layout()

        self.canvas_periodo.draw()

    # ==========================================
    # CALCULAR VARIAÇÃO PERCENTUAL
    # ==========================================

    def calcular_variacao(self, anterior, atual):

        if anterior == 0:

            if atual == 0:
                return "0,00%"

            return "Sem base anterior"

        variacao = (
            (atual - anterior) / anterior
        ) * 100

        return f"{variacao:+.2f}%"

    # ==========================================
    # COMPARAR DOIS PERÍODOS
    # ==========================================

    def comparar_periodos(self):

        inicio1 = self.periodo1_inicio.date().toPython()

        fim1 = self.periodo1_fim.date().toPython()

        inicio2 = self.periodo2_inicio.date().toPython()

        fim2 = self.periodo2_fim.date().toPython()

        if not self.validar_periodo(inicio1, fim1):
            return

        if not self.validar_periodo(inicio2, fim2):
            return

        tipo = self.tipo_comparacao.currentData()

        try:

            with conectar() as conexao:

                with conexao.cursor() as cursor:

                    consulta = """
                        SELECT
                            produto.nome,
                            produto.tipo,

                            COALESCE(
                                SUM(
                                    venda.quantidade_venda
                                ) FILTER (
                                    WHERE venda.data_venda
                                    BETWEEN %s AND %s
                                ), 0
                            ) AS total_periodo1,

                            COALESCE(
                                SUM(
                                    venda.quantidade_venda
                                ) FILTER (
                                    WHERE venda.data_venda
                                    BETWEEN %s AND %s
                                ), 0
                            ) AS total_periodo2

                        FROM produto

                        LEFT JOIN venda
                            ON produto.produto_id =
                               venda.produto_id

                        WHERE 1 = 1
                    """

                    parametros = [
                        inicio1,
                        fim1,
                        inicio2,
                        fim2
                    ]

                    if tipo is not None:

                        consulta += """
                            AND produto.tipo = %s
                        """

                        parametros.append(tipo)

                    consulta += """
                        GROUP BY
                            produto.produto_id,
                            produto.nome,
                            produto.tipo
                    """

                    cursor.execute(
                        consulta,
                        parametros
                    )

                    resultados = cursor.fetchall()

            # REMOVER PRODUTOS SEM VENDAS
            # NOS DOIS PERÍODOS

            resultados = [
                item for item in resultados
                if item[2] > 0 or item[3] > 0
            ]

            # ORDENAÇÃO

            opcao = (
                self.ordenacao_comparacao.currentIndex()
            )

            if opcao == 0:

                resultados.sort(
                    key=lambda item: item[2],
                    reverse=True
                )

            elif opcao == 1:

                resultados.sort(
                    key=lambda item: item[2]
                )

            elif opcao == 2:

                resultados.sort(
                    key=lambda item: item[3],
                    reverse=True
                )

            elif opcao == 3:

                resultados.sort(
                    key=lambda item: item[3]
                )

            elif opcao == 4:

                resultados.sort(
                    key=lambda item: item[3] - item[2],
                    reverse=True
                )

            elif opcao == 5:

                resultados.sort(
                    key=lambda item: item[3] - item[2]
                )

            # TOTAIS DOS PERÍODOS

            total1 = sum(
                item[2] for item in resultados
            )

            total2 = sum(
                item[3] for item in resultados
            )

            variacao_total = self.calcular_variacao(
                total1,
                total2
            )

            self.indicador_comparacao.setText(
                f"Período 1: {total1} unidades | "
                f"Período 2: {total2} unidades | "
                f"Variação: {variacao_total}"
            )

            # PREENCHER TABELA

            self.tabela_comparacao.setRowCount(
                len(resultados)
            )

            for linha, resultado in enumerate(resultados):

                nome, tipo, quantidade1, quantidade2 = resultado

                diferenca = quantidade2 - quantidade1

                variacao = self.calcular_variacao(
                    quantidade1,
                    quantidade2
                )

                valores = [
                    nome,
                    tipo,
                    quantidade1,
                    quantidade2,
                    f"{diferenca:+d}",
                    variacao
                ]

                for coluna, valor in enumerate(valores):

                    self.tabela_comparacao.setItem(
                        linha,
                        coluna,
                        QTableWidgetItem(str(valor))
                    )

            # GERAR GRÁFICO COMPARATIVO

            self.gerar_grafico_comparacao(
                resultados
            )

        except Exception as erro:

            QMessageBox.critical(
                self,
                "Erro",
                str(erro)
            )

    # ==========================================
    # GRÁFICO COMPARATIVO
    # ==========================================

    def gerar_grafico_comparacao(self, resultados):

        self.figura_comparacao.clear()

        eixo = self.figura_comparacao.add_subplot(111)

        if not resultados:

            eixo.text(
                0.5,
                0.5,
                "Nenhuma venda encontrada.",
                ha="center",
                va="center"
            )

            eixo.set_axis_off()

        else:

            dados = resultados[:15]

            nomes = [
                item[0] for item in dados
            ]

            periodo1 = [
                item[2] for item in dados
            ]

            periodo2 = [
                item[3] for item in dados
            ]

            posicoes = list(
                range(len(nomes))
            )

            largura = 0.35

            barras1 = eixo.bar(
                [
                    posicao - largura / 2
                    for posicao in posicoes
                ],
                periodo1,
                width=largura,
                label="Período 1",
                color="#64748B"
            )

            barras2 = eixo.bar(
                [
                    posicao + largura / 2
                    for posicao in posicoes
                ],
                periodo2,
                width=largura,
                label="Período 2",
                color="#2563EB"
            )

            eixo.set_xticks(posicoes)

            eixo.set_xticklabels(
                nomes,
                rotation=30,
                ha="right"
            )

            eixo.set_title(
                "Comparação de vendas entre períodos"
            )

            eixo.set_ylabel(
                "Unidades vendidas"
            )

            eixo.bar_label(
                barras1,
                padding=3,
                fontsize=8
            )

            eixo.bar_label(
                barras2,
                padding=3,
                fontsize=8
            )

            eixo.margins(y=0.20)

            eixo.legend()

            eixo.grid(
                axis="y",
                alpha=0.2
            )

        self.figura_comparacao.tight_layout()

        self.canvas_comparacao.draw()