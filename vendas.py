class EstoqueInsuficiente(Exception):
    pass


def registrar_venda(con, cliente_id, itens, data):
    """Registra uma venda. itens = {produto_id: quantidade}.

    Tudo acontece em uma transação: se um item falhar, nada é gravado.
    """
    if not itens:
        raise ValueError("A venda precisa ter pelo menos um item")

    with con:
        venda_id = con.execute(
            "INSERT INTO vendas (cliente_id, data) VALUES (?, ?)",
            (cliente_id, data),
        ).lastrowid

        for produto_id, quantidade in itens.items():
            if quantidade <= 0:
                raise ValueError("A quantidade deve ser maior que zero")

            baixa = con.execute(
                """UPDATE produtos SET estoque = estoque - ?
                   WHERE id = ? AND estoque >= ?""",
                (quantidade, produto_id, quantidade),
            )
            if baixa.rowcount == 0:
                raise EstoqueInsuficiente(
                    f"Produto {produto_id} inexistente ou sem estoque"
                )

            con.execute(
                """INSERT INTO itens_venda
                   SELECT ?, id, ?, preco_centavos FROM produtos WHERE id = ?""",
                (venda_id, quantidade, produto_id),
            )
    return venda_id
