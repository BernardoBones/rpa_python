from db.database import get_conn, salvar_pedido, buscar_pedidos_pendentes, atualizar_status

if __name__ == "__main__":
    # 1. Salva pedido fictício
    pedido_id = salvar_pedido(
        uid="teste-001",
        nome="João Silva",
        email="joao@empresa.com",
        itens=[
            {"descricao": "Consultoria", "qtd": "3h", "valor": 150.00},
            {"descricao": "Suporte",     "qtd": "1h", "valor": 80.00},
        ],
        total=230.00
    )

    if pedido_id:
        print(f"✅ Pedido #{pedido_id} salvo no banco!")
    else:
        print("⚠️  Pedido já existia no banco (uid duplicado).")

    # 2. Busca pendentes
    pendentes = buscar_pedidos_pendentes()
    print(f"📋 Pedidos pendentes: {len(pendentes)}")
    for p in pendentes:
        print(f"   #{p['id']} - {p['cliente_nome']} - R${p['total']} - {p['status']}")

    # 3. Atualiza status
    if pedido_id:
        atualizar_status(pedido_id, "processando")
        print(f"🔄 Status do pedido #{pedido_id} atualizado para 'processando'")