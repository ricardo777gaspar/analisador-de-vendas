import sys
from pathlib import Path

# CONFIGURAR CAMINHO DOS IMPORTS

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from telas.dashboard import Dashboard
from telas.produtos import Produtos
from telas.compras import Compras
from telas.vendas import Vendas
from telas.analises import Analises
from telas.estoque import Estoque

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QStackedWidget
)

from PySide6.QtCore import Qt


class JanelaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()

        # ==========================================
        # CONFIGURAÇÕES DA JANELA
        # ==========================================

        self.setWindowTitle("Analisador de Vendas")
        self.resize(1200, 750)
        self.setMinimumSize(900, 600)

        # ==========================================
        # CONTAINER PRINCIPAL
        # ==========================================

        container = QWidget()
        self.setCentralWidget(container)

        layout_principal = QHBoxLayout(container)
        layout_principal.setContentsMargins(0, 0, 0, 0)
        layout_principal.setSpacing(0)

        # ==========================================
        # MENU LATERAL
        # ==========================================

        menu_lateral = QWidget()
        menu_lateral.setObjectName("menu_lateral")
        menu_lateral.setFixedWidth(240)

        layout_menu = QVBoxLayout(menu_lateral)
        layout_menu.setContentsMargins(15, 25, 15, 20)
        layout_menu.setSpacing(10)

        titulo = QLabel("ANALISADOR\nDE VENDAS")
        titulo.setObjectName("titulo_menu")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout_menu.addWidget(titulo)
        layout_menu.addSpacing(25)

        # ==========================================
        # BOTÕES DO MENU
        # ==========================================

        botao_dashboard = QPushButton("Dashboard")
        botao_produtos = QPushButton("Produtos")
        botao_compras = QPushButton("Compras")
        botao_vendas = QPushButton("Vendas")
        botao_analises = QPushButton("Análises")
        botao_estoque = QPushButton("Estoque")
        botao_sair = QPushButton("Sair")

        layout_menu.addWidget(botao_dashboard)
        layout_menu.addWidget(botao_produtos)
        layout_menu.addWidget(botao_compras)
        layout_menu.addWidget(botao_vendas)
        layout_menu.addWidget(botao_analises)
        layout_menu.addWidget(botao_estoque)

        layout_menu.addStretch()

        layout_menu.addWidget(botao_sair)

        # ==========================================
        # ÁREA DAS TELAS
        # ==========================================

        self.telas = QStackedWidget()
        self.telas.setObjectName("area_telas")

        # DASHBOARD

        self.dashboard = Dashboard()

        self.telas.addWidget(self.dashboard)

        # PRODUTOS

        self.produtos = Produtos()

        self.telas.addWidget(self.produtos)

        # COMPRAS

        self.compras = Compras()

        self.telas.addWidget(self.compras)

        # VENDAS

        self.vendas = Vendas()

        self.telas.addWidget(self.vendas)

        # ANÁLISES

        self.analises = Analises()

        self.telas.addWidget(self.analises)

        # ESTOQUE

        self.estoque = Estoque()

        self.telas.addWidget(self.estoque)

        # ==========================================
        # CONECTAR BOTÕES ÀS TELAS
        # ==========================================

        botao_dashboard.clicked.connect(
            self.abrir_dashboard
        )

        botao_produtos.clicked.connect(
            self.abrir_produtos
        )

        botao_compras.clicked.connect(
            self.abrir_compras
        )

        botao_vendas.clicked.connect(
            self.abrir_vendas
        )

        botao_analises.clicked.connect(
            self.abrir_analises
        )

        botao_estoque.clicked.connect(
            self.abrir_estoque
        )

        botao_sair.clicked.connect(self.close)

        # ==========================================
        # ADICIONAR MENU E TELAS
        # ==========================================

        layout_principal.addWidget(menu_lateral)
        layout_principal.addWidget(self.telas, 1)

        # ==========================================
        # ESTILO VISUAL
        # ==========================================

        self.setStyleSheet("""
            QMainWindow {
                background-color: #F1F5F9;
            }

            QWidget#menu_lateral {
                background-color: #0F172A;
            }

            QLabel#titulo_menu {
                color: white;
                font-size: 22px;
                font-weight: bold;
            }

            QPushButton {
                background-color: #1E293B;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 15px;
                font-size: 15px;
                text-align: left;
            }

            QPushButton:hover {
                background-color: #2563EB;
            }

            QPushButton:pressed {
                background-color: #1D4ED8;
            }

            QStackedWidget#area_telas {
                background-color: #F1F5F9;
            }

            QLabel#titulo_tela {
                color: #0F172A;
                font-size: 30px;
                font-weight: bold;
            }
        """)

        # CARREGAR DASHBOARD AO INICIAR

        self.dashboard.carregar_dados()

    # ==========================================
    # ABRIR DASHBOARD
    # ==========================================

    def abrir_dashboard(self):

        self.telas.setCurrentIndex(0)

        self.dashboard.carregar_dados()

    # ==========================================
    # ABRIR PRODUTOS
    # ==========================================

    def abrir_produtos(self):

        self.telas.setCurrentIndex(1)

        self.produtos.carregar_produtos()

    # ==========================================
    # ABRIR COMPRAS
    # ==========================================

    def abrir_compras(self):

        self.telas.setCurrentIndex(2)

        self.compras.carregar_produtos()

        self.compras.carregar_compras()

    # ==========================================
    # ABRIR VENDAS
    # ==========================================

    def abrir_vendas(self):

        self.telas.setCurrentIndex(3)

        self.vendas.carregar_produtos()

        self.vendas.carregar_vendas()

    # ==========================================
    # ABRIR ANÁLISES
    # ==========================================

    def abrir_analises(self):

        self.telas.setCurrentIndex(4)

        self.analises.carregar_tipos()

        if self.analises.abas.currentIndex() == 0:

            self.analises.analisar_periodo()

        else:

            self.analises.comparar_periodos()

    # ==========================================
    # ABRIR ESTOQUE
    # ==========================================

    def abrir_estoque(self):

        self.telas.setCurrentIndex(5)

        self.estoque.carregar_estoque()


# ==========================================
# INICIAR A APLICAÇÃO
# ==========================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    janela = JanelaPrincipal()
    janela.show()

    sys.exit(app.exec())