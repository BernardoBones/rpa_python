CREATE TABLE IF NOT EXISTS pedidos (
    id            SERIAL PRIMARY KEY,
    email_uid     TEXT UNIQUE,
    cliente_nome  TEXT,
    cliente_email TEXT,
    itens         JSONB,
    total         NUMERIC(10,2),
    status        TEXT DEFAULT 'recebido',
    fatura_pdf    TEXT,
    criado_em     TIMESTAMP DEFAULT NOW(),
    atualizado_em TIMESTAMP DEFAULT NOW()
);