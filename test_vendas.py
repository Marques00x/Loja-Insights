import unittest

from banco import conectar
from vendas import EstoqueInsuficiente, registrar_venda


class TestVendas(unittest.TestCase):
    def setUp(self):
        self.con = conectar(":memory:")
        with self.con:
            self.con.execute("INSERT INTO clientes VALUES (1, 'Ana', 'ana@example.com', 'Recife')")
            self.con.execute("INSERT INTO produtos VALUES (1, 'Mouse', 'Periféricos', 5000, 10, 3)")
            self.con.execute("INSERT INTO produtos VALUES (2, 'Cabo', 'Acessórios', 2000, 1, 3)")

    def tearDown(self):
        self.con.close()

    def estoque(self, produto_id):
        return self.con.execute(
            "SELECT estoque FROM produtos WHERE id = ?", (produto_id,)
        ).fetchone()[0]

    def test_venda_baixa_estoque(self):
        registrar_venda(self.con, 1, {1: 4}, "2026-01-10")
        self.assertEqual(self.estoque(1), 6)

    def test_falha_desfaz_a_venda_inteira(self):
        with self.assertRaises(EstoqueInsuficiente):
            registrar_venda(self.con, 1, {1: 2, 2: 5}, "2026-01-10")
        self.assertEqual(self.estoque(1), 10)
        total = self.con.execute("SELECT COUNT(*) FROM vendas").fetchone()[0]
        self.assertEqual(total, 0)

    def test_preco_historico_nao_muda(self):
        registrar_venda(self.con, 1, {1: 1}, "2026-01-10")
        with self.con:
            self.con.execute("UPDATE produtos SET preco_centavos = 9000 WHERE id = 1")
        preco = self.con.execute("SELECT preco_centavos FROM itens_venda").fetchone()[0]
        self.assertEqual(preco, 5000)


if __name__ == "__main__":
    unittest.main()
