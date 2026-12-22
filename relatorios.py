FATURAMENTO_MENSAL = """
WITH mensal AS (
    SELECT strftime('%Y-%m', v.data) AS mes,
           SUM(i.quantidade * i.preco_centavos) / 100.0 AS faturamento
    FROM vendas v
    JOIN itens_venda i ON i.venda_id = v.id
    GROUP BY mes
)
SELECT mes,
       faturamento,
       ROUND(100.0 * (faturamento - LAG(faturamento) OVER (ORDER BY mes))
             / LAG(faturamento) OVER (ORDER BY mes), 1) AS variacao_pct
FROM mensal
ORDER BY mes
"""

TOP_PRODUTOS_POR_CATEGORIA = """
WITH ranking AS (
    SELECT p.categoria,
           p.nome AS produto,
           SUM(i.quantidade * i.preco_centavos) / 100.0 AS faturamento,
           RANK() OVER (
               PARTITION BY p.categoria
               ORDER BY SUM(i.quantidade * i.preco_centavos) DESC
           ) AS posicao
    FROM itens_venda i
    JOIN produtos p ON p.id = i.produto_id
    GROUP BY p.id
)
SELECT * FROM ranking WHERE posicao <= 2 ORDER BY categoria, posicao
"""

CLIENTES_INATIVOS = """
SELECT c.nome, c.email, MAX(v.data) AS ultima_compra
FROM clientes c
LEFT JOIN vendas v ON v.cliente_id = c.id
GROUP BY c.id
HAVING ultima_compra IS NULL
    OR ultima_compra < date((SELECT MAX(data) FROM vendas), '-60 days')
ORDER BY ultima_compra
"""

ESTOQUE_BAIXO = """
SELECT nome, categoria, estoque, estoque_minimo
FROM produtos
WHERE estoque <= estoque_minimo
ORDER BY estoque
"""

RELATORIOS = {
    "Faturamento mensal": FATURAMENTO_MENSAL,
    "Top produtos por categoria": TOP_PRODUTOS_POR_CATEGORIA,
    "Clientes inativos (60 dias)": CLIENTES_INATIVOS,
    "Estoque baixo": ESTOQUE_BAIXO,
}


if __name__ == "__main__":
    from banco import conectar

    con = conectar()
    for titulo, sql in RELATORIOS.items():
        print(f"\n== {titulo} ==")
        for linha in con.execute(sql):
            print(" | ".join(str(valor) for valor in linha))
    con.close()
