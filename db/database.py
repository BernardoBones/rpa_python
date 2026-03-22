import psycopg2
import psycopg2.extras
from dotenv import load_dotenv
import os

load_dotenv()

def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "pedidos"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASS", "")
    )

def salvar_pedido(uid, nome, email, itens, total):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO pedidos (email_uid, cliente_nome, cliente_email, itens, total)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (email_uid) DO NOTHING
                RETURNING id
            """, (uid, nome, email, psycopg2.extras.Json(itens), total))
            row = cur.fetchone()
            return row[0] if row else None

def buscar_pedidos_pendentes():
    with get_conn() as conn:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute("""
                SELECT * FROM pedidos WHERE status = 'recebido' ORDER BY criado_em
            """)
            return cur.fetchall()

def atualizar_status(pedido_id, status, pdf_path=None):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE pedidos
                SET status = %s,
                    fatura_pdf = COALESCE(%s, fatura_pdf),
                    atualizado_em = NOW()
                WHERE id = %s
            """, (status, pdf_path, pedido_id))