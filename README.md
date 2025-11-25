# Desafio Técnico — Solução em Python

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

```powershell
python main.py --juros
# O script entra em modo interativo e pede duas entradas:
# 1) Valor (ex: 1234.56) — digite o número sem símbolo
# 2) Data de vencimento no formato DD-MM-YYYY (ex: 10-11-2025)
#
# Exemplo de sessão interativa:
# Valor (ex: 1234.56): 1000.00
# Data de vencimento (DD-MM-YYYY): 10-11-2025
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
- Movimentações de estoque: modo interativo por CLI; identificador gerado automaticamente (UUID v4); o sistema permite saldo negativo conforme opção do enunciado.
- Juros: juros simples de 2.5% ao dia (`valor * 0.025 * dias`), aplicados somente para dias positivos de atraso.

Observações para avaliação
- O `main.py` expõe funções testáveis: `calcular_comissoes`, `calcular_juros` e a rotina interativa de estoque.
- Para testes automatizados, importe as funções e verifique os resultados com diferentes entradas (valores próximos aos limites: 99.99, 100, 499.99, 500).

**Running tests**

 - Requisitos: Python 3.10+ (o código usa apenas stdlib) — não é necessário instalar pacotes.
 - Executar todos os testes:

```powershell
python -m unittest discover -v
```

 - Executar apenas o arquivo de testes específico:

```powershell
python -m unittest tests.test_main -v
```

 - O que os testes cobrem:
	- `test_comissao_limites`: valida as regras de comissões nas fronteiras (menor que 100, entre 100 e 499.99, e >= 500). Garante arredondamento com `Decimal`.
	- `test_juros_zero_e_pos`: valida que não haja juros quando não há atraso e que o cálculo de juros simples (2.5% ao dia) aplique corretamente para dias positivos.

 - Saída esperada quando tudo passa:

```
----------------------------------------------------------------------
Ran 2 tests in 0.00s

OK
```

**Project structure (resumo)**

 - `main.py` — implementação das três funcionalidades e CLI.
 - `data/vendas.json` — exemplo de entradas para o cálculo de comissões.
 - `data/estoque.json` — exemplo de estoque inicial usado pelo modo interativo.
 - `tests/test_main.py` — testes unitários mínimos para garantir a lógica central.

**Tips para apresentação rápida**

 - Abra o terminal na pasta do projeto e execute os testes para provar qualidade:

```powershell
python -m unittest discover -v
```

 - Mostre rapidamente cada comando principal:
	- `python main.py --comissoes data/vendas.json` (explique regras e mostre saída)
	- `python main.py --estoque-interativo data/estoque.json` (mostre criação de movimento)
	- `python main.py --juros --valor 1000.00 --vencimento 2025-11-10` (mostre cálculo de juros)

Se quiser, gere um roteiro de apresentação (script com o que dizer em ~3 minutos) usando este repositório como referência.
