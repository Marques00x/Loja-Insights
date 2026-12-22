# Loja Insights

Sistema de vendas e estoque com dashboard, feito em Python e SQL.

## Perguntas que o projeto responde

- Como o faturamento varia de um mês para o outro?
- Quais produtos mais faturam em cada categoria?
- Quais clientes não compram há mais de 60 dias?
- Quais produtos precisam de reposição?

## Como rodar

```bash
pip install -r requirements.txt
python seed.py
python -m streamlit run app.py
```

O `seed.py` apaga e recria o banco `loja.db` a cada execução.

Relatórios no terminal: `python relatorios.py`

Testes: `python -m unittest -v`

## Decisões técnicas

- Venda e baixa de estoque na mesma transação
- Preço gravado no item, para preservar o histórico
- Valores em centavos, para evitar erros de arredondamento
- Consultas parametrizadas, contra SQL injection
- CTEs e window functions (LAG e RANK) nos relatórios

## Tecnologias

Python, SQLite, pandas, Streamlit e unittest

Os dados são fictícios, gerados por `seed.py`.
