import os
import sys
import psycopg

from pathlib import Path
from dotenv import load_dotenv


# IDENTIFICAR O MODO DE EXECUÇÃO

if getattr(sys, "frozen", False):

    # EXECUÇÃO PELO .EXE

    pasta_base = Path(sys.executable).resolve().parent

else:

    # EXECUÇÃO PELO PYTHON

    pasta_base = Path(__file__).resolve().parent.parent


# CARREGAR VARIÁVEIS DE AMBIENTE

load_dotenv(pasta_base / ".env")


# CONECTAR AO POSTGRESQL

def conectar():

    conexao = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connect_timeout=5
    )

    return conexao