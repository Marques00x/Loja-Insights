CREATE TABLE IF NOT EXISTS clientes (
    id     INTEGER PRIMARY KEY,
    nome   TEXT NOT NULL,
    email  TEXT NOT NULL UNIQUE,
    cidade TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS produtos (
    id             INTEGER PRIMARY KEY,
    nome           TEXT NOT NULL UNIQUE,
    categoria      TEXT NOT NULL,
    preco_centavos INTEGER NOT NULL CHECK (preco_centavos > 0),
    estoque        INTEGER NOT NULL CHECK (estoque >= 0),
    estoque_minimo INTEGER NOT NULL DEFAULT 10
);

CREATE TABLE IF NOT EXISTS vendas (
    id         INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes(id),
    data       TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS itens_venda (
    venda_id       INTEGER NOT NULL REFERENCES vendas(id),
    produto_id     INTEGER NOT NULL REFERENCES produtos(id),
    quantidade     INTEGER NOT NULL CHECK (quantidade > 0),
    preco_centavos INTEGER NOT NULL,
    PRIMARY KEY (venda_id, produto_id)
);

CREATE INDEX IF NOT EXISTS idx_vendas_data ON vendas(data);
CREATE INDEX IF NOT EXISTS idx_vendas_cliente ON vendas(cliente_id);
CREATE INDEX IF NOT EXISTS idx_itens_produto ON itens_venda(produto_id);
