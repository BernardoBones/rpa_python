import re
import base64
from dotenv import load_dotenv
import os

load_dotenv()

# Template genérico esperado no corpo do e-mail:
#
# Cliente: João Silva
# Email: joao@email.com
# Item: Descrição - Qtd - R$00,00
# Item: Descrição - Qtd - R$00,00

def parsear_pedido(corpo, uid):
    nome  = re.search(r"Cliente:\s*(.+)", corpo)
    email = re.search(r"Email:\s*(.+)", corpo)
    itens = re.findall(r"Item:\s*(.+?)\s*-\s*(.+?)\s*-\s*R\$([\d,\.]+)", corpo)

    if not nome or not email or not itens:
        print(f"⚠️  E-mail UID {uid} não reconhecido como pedido.")
        return None

    itens_lista = [
        {
            "descricao": d.strip(),
            "qtd":       q.strip(),
            "valor":     float(v.replace(",", "."))
        }
        for d, q, v in itens
    ]

    return {
        "uid":   uid,
        "nome":  nome.group(1).strip(),
        "email": email.group(1).strip(),
        "itens": itens_lista,
        "total": sum(i["valor"] for i in itens_lista),
    }

def testar_parser():
    email_ficticio = """
Cliente: João Silva
Email: joao@empresa.com
Item: Consultoria - 3h - R$150,00
Item: Suporte - 1h - R$80,00
"""
    resultado = parsear_pedido(email_ficticio, uid="teste-001")

    if resultado:
        print("✅ Parser OK!")
        print(f"   Cliente : {resultado['nome']}")
        print(f"   Email   : {resultado['email']}")
        print(f"   Itens   : {len(resultado['itens'])}")
        print(f"   Total   : R${resultado['total']:.2f}")
    else:
        print("❌ Parser falhou.")

if __name__ == "__main__":
    testar_parser()