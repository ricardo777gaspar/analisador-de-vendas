-- =========================================================
-- BANCO DE DADOS - ANALISADOR DE VENDAS
-- PostgreSQL
-- =========================================================


-- =========================================================
-- TABELA PRODUTO
-- =========================================================

CREATE TABLE produto (
    produto_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome VARCHAR(100) NOT NULL UNIQUE,
    tipo VARCHAR(100) NOT NULL
);


-- =========================================================
-- TABELA COMPRA
-- =========================================================

CREATE TABLE compra (
    compra_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    produto_id INTEGER NOT NULL,

    quantidade_compra INTEGER NOT NULL
        CHECK (quantidade_compra > 0),

    data_compra DATE NOT NULL,

    FOREIGN KEY (produto_id)
        REFERENCES produto(produto_id)
);


-- =========================================================
-- TABELA VENDA
-- =========================================================

CREATE TABLE venda (
    venda_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    produto_id INTEGER NOT NULL,

    quantidade_venda INTEGER NOT NULL
        CHECK (quantidade_venda > 0),

    data_venda DATE NOT NULL,

    FOREIGN KEY (produto_id)
        REFERENCES produto(produto_id)
);