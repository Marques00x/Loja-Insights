"""Recria o banco com dados fictícios: 40 clientes, 12 produtos, 600 vendas."""
import random
from datetime import date, timedelta

from banco import PASTA, conectar
from vendas import registrar_venda

PRODUTOS = [
    ("Mouse sem fio", "Periféricos", 8990), ("Teclado mecânico", "Periféricos", 24990),
    ("Webcam HD", "Periféricos", 15990), ("Headset", "Áudio", 19990),
    ("Caixa Bluetooth", "Áudio", 17990), ("Microfone USB", "Áudio", 29990),
    ("SSD 1TB", "Armazenamento", 39990), ("Pen drive 64GB", "Armazenamento", 3990),
    ("HD externo 2TB", "Armazenamento", 44990), ("Cabo HDMI", "Acessórios", 2990),
    ("Suporte notebook", "Acessórios", 9990), ("Hub USB-C", "Acessórios", 13990),
]
CIDADES = ["São Paulo", "Recife", "Curitiba", "Salvador", "Belo Horizonte"]


def main():
    random.seed(42)
    (PASTA / "loja.db").unlink(missing_ok=True)
    con = conectar()
    with con:
        con.executemany(
            "INSERT INTO clientes (nome, email, cidade) VALUES (?, ?, ?)",
            [(f"Cliente {n}", f"cliente{n}@example.com", random.choice(CIDADES))
             for n in range(1, 41)],
        )
        con.executemany(
            "INSERT INTO produtos (nome, categoria, preco_centavos, estoque) VALUES (?, ?, ?, ?)",
            [(*produto, 1000) for produto in PRODUTOS],
        )

    inicio = date(2026, 1, 1)
    for _ in range(600):
        cliente = random.randint(1, 40)
        # Clientes 36 a 40 só compram no primeiro semestre
        dia = random.randint(0, 180 if cliente > 35 else 333)
        itens = {p: random.randint(1, 3) for p in random.sample(range(1, 13), 2)}
        registrar_venda(con, cliente, itens, (inicio + timedelta(days=dia)).isoformat())

    # Simula o inventário atual
    with con:
        con.executemany(
            "UPDATE produtos SET estoque = ? WHERE id = ?",
            [(random.randint(2, 60), p) for p in range(1, 13)],
        )
    con.close()
    print("Banco criado: loja.db")


if __name__ == "__main__":
    main()
