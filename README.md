# Desafio Técnico — Como Nao foi requisitado nada especifico, usarei Python que é oq mais estudo.

Este repositório contém uma solução em `Python` para os três itens do desafio: cálculo de comissões, movimentação interativa de estoque e cálculo de juros por atraso.

Arquivos principais
- `main.py` — script CLI com as três funcionalidades.
- `data/vendas.json` — dados de vendas (fornecidos no enunciado).
- `data/estoque.json` — dados iniciais de estoque (fornecidos no enunciado).

Como executar

- Calcular comissões (detalhado por venda e total por vendedor):

```powershell
python main.py --comissoes data/vendas.json
```

- Entrar no modo interativo de movimentação de estoque:

```powershell
python main.py --estoque-interativo data/estoque.json
```

- Calcular juros por atraso (modo argumento):

```powershell
python main.py --juros --valor 1000.00 --vencimento 2025-11-10
```

- Calcular juros por atraso (modo interativo):
- Calcular juros por atraso (modo interativo):

```powershell
python main.py --juros
# O script entra em modo interativo e pede duas entradas:
# 1) Valor (ex: 1234.56) — digite o número sem símbolo
# 2) Data de vencimento no formato DD-MM-YYYY (ex: 10-11-2025)
#
# Exemplo de sessão interativa (usuário em negrito abaixo):
# Valor (ex: 1234.56): **1000.00**
# Data de vencimento (DD-MM-YYYY): **10-11-2025**
#
# Saída esperada:
# Valor original: R$ 1000.00
# Vencimento: 2025-11-10
# Dias em atraso: 10
# Juros total (2.5% ao dia): R$ 250.00
# Valor final: R$ 1250.00
```

Decisões importantes
- Arredondamento: `Decimal` com 2 casas e `ROUND_HALF_EVEN` (banco).
- Movimentações de estoque: modo interativo por CLI; identificador gerado automaticamente (UUID v4); saídas podem deixar estoque negativo (conforme escolha).
- Juros: juros simples de 2.5% ao dia (multiplicação direta `valor * 0.025 * dias`), aplicados somente para dias positivos de atraso.

Observações para avaliação
- O `main.py` expõe funções testáveis: `calcular_comissoes`, `calcular_juros` e a rotina interativa de estoque.
- Para testes automatizados, importe as funções e verifique os resultados com diferentes entradas (valores próximos aos limites: 99.99, 100, 499.99, 500).
