#!/usr/bin/env python3
"""Solução para o desafio técnico: comissões, estoque interativo e cálculo de juros.

Uso: python main.py --comissoes data/vendas.json
      python main.py --estoque-interativo data/estoque.json
      python main.py --juros --valor 1000 --vencimento 2025-11-10
"""
from __future__ import annotations
import argparse
import json
import uuid
from decimal import Decimal, ROUND_HALF_EVEN, getcontext
from datetime import date, datetime
from typing import Dict, Any
import os
import sys

getcontext().prec = 28


def format_currency(d: Decimal) -> str:
    q = d.quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)
    return f"R$ {q:.2f}"


def calcular_comissoes(vendas_data: Dict[str, Any]) -> Dict[str, Any]:
    resultados: Dict[str, Any] = {}
    for rec in vendas_data.get('vendas', []):
        vendedor = rec.get('vendedor')
        valor = Decimal(str(rec.get('valor')))
        if valor < Decimal('100'):
            com = Decimal('0')
        elif valor < Decimal('500'):
            com = valor * Decimal('0.01')
        else:
            com = valor * Decimal('0.05')

        com = com.quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)

        if vendedor not in resultados:
            resultados[vendedor] = {'vendas': [], 'total': Decimal('0.00')}

        resultados[vendedor]['vendas'].append({'valor': valor, 'comissao': com})
        resultados[vendedor]['total'] += com

    # quantize totals
    for v in resultados.values():
        v['total'] = v['total'].quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)

    return resultados


def imprimir_comissoes(resultados: Dict[str, Any]) -> None:
    for vendedor, info in resultados.items():
        print(f"Vendedor: {vendedor}")
        for idx, venda in enumerate(info['vendas'], start=1):
            valor = venda['valor'].quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)
            com = venda['comissao']
            print(f"  Venda {idx}: {format_currency(valor)} -> Comissão {format_currency(com)}")
        print(f"  Total comissão: {format_currency(info['total'])}\n")


def carregar_json_caminho(path: str) -> Dict[str, Any]:
    if not os.path.exists(path):
        print(f"Arquivo não encontrado: {path}")
        sys.exit(1)
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def salvar_estoque(path: str, data: Dict[str, Any]) -> None:
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def estoque_interativo(estoque_path: str) -> None:
    dados = carregar_json_caminho(estoque_path)
    produtos = {p['codigoProduto']: p for p in dados.get('estoque', [])}
    print("Modo interativo de movimentação de estoque. Digite 'q' para sair a qualquer momento.")
    while True:
        codigo_raw = input("Código do produto (ou 'q' para sair): ").strip()
        if codigo_raw.lower() == 'q':
            break
        try:
            codigo = int(codigo_raw)
        except ValueError:
            print("Código inválido. Digite um número de produto.")
            continue

        produto = produtos.get(codigo)
        if not produto:
            print(f"Produto com código {codigo} não encontrado.")
            continue

        tipo = input("Tipo (entrada/saida): ").strip().lower()
        if tipo not in ('entrada', 'saida'):
            print("Tipo inválido. Digite 'entrada' ou 'saida'.")
            continue

        quantidade_raw = input("Quantidade (número inteiro): ").strip()
        try:
            quantidade = int(quantidade_raw)
            if quantidade < 0:
                raise ValueError()
        except ValueError:
            print("Quantidade inválida. Deve ser inteiro não-negativo.")
            continue

        descricao = input("Descrição da movimentação: ").strip()
        mov_id = str(uuid.uuid4())
        timestamp = datetime.now().isoformat()

        if tipo == 'entrada':
            produto['estoque'] = int(produto.get('estoque', 0)) + quantidade
        else:
            # permite estoque negativo conforme especificado
            produto['estoque'] = int(produto.get('estoque', 0)) - quantidade

        print('\n--- Movimentação registrada ---')
        print(f"ID: {mov_id}")
        print(f"Timestamp: {timestamp}")
        print(f"Produto: {produto['codigoProduto']} - {produto['descricaoProduto']}")
        print(f"Tipo: {tipo}  Quantidade: {quantidade}")
        print(f"Estoque final: {produto['estoque']}\n")

        # conforme enunciado: não salvamos automaticamente, apenas retornamos o estoque final


def calcular_juros(valor: Decimal, vencimento: date, hoje: date | None = None, taxa_diaria: Decimal = Decimal('0.025')) -> Dict[str, Any]:
    if hoje is None:
        hoje = date.today()
    dias = (hoje - vencimento).days
    if dias < 0:
        dias = 0
    juros = (valor * taxa_diaria * Decimal(dias)).quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)
    total = (valor + juros).quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)
    return {'valor': valor.quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN), 'vencimento': vencimento.isoformat(), 'dias_atraso': dias, 'juros': juros, 'total': total}


def cli() -> None:
    parser = argparse.ArgumentParser(description='Ferramenta do desafio técnico')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--comissoes', metavar='VENDAS_JSON', help='Calcular comissões a partir do JSON de vendas')
    group.add_argument('--estoque-interativo', metavar='ESTOQUE_JSON', help='Iniciar modo interativo de movimentação de estoque (JSON)')
    group.add_argument('--juros', action='store_true', help='Calcular juros por atraso (interativo ou com args)')

    parser.add_argument('--valor', help='Valor para cálculo de juros (ex: 1000.00)')
    parser.add_argument('--vencimento', help='Data de vencimento no formato YYYY-MM-DD')

    args = parser.parse_args()

    if args.comissoes:
        data = carregar_json_caminho(args.comissoes)
        resultados = calcular_comissoes(data)
        imprimir_comissoes(resultados)
        return

    if args.estoque_interativo:
        estoque_interativo(args.estoque_interativo)
        return

    if args.juros:
        if args.valor and args.vencimento:
            try:
                valor = Decimal(str(args.valor))
                venc = datetime.strptime(args.vencimento, '%Y-%m-%d').date()
            except Exception as e:
                print(f"Erro ao parsear argumentos: {e}")
                sys.exit(1)
            res = calcular_juros(valor, venc)
            print(f"Valor original: {format_currency(res['valor'])}")
            print(f"Vencimento: {res['vencimento']}")
            print(f"Dias em atraso: {res['dias_atraso']}")
            print(f"Juros total (2.5% ao dia): {format_currency(res['juros'])}")
            print(f"Valor final: {format_currency(res['total'])}")
            return

        # modo interativo
        valor_raw = input('Valor (ex: 1234.56): ').strip()
        venc_raw = input('Data de vencimento (DD-MM-YYYY): ').strip()
        try:
            valor = Decimal(str(valor_raw))
            # aceitar formato DD-MM-YYYY no modo interativo
            venc = datetime.strptime(venc_raw, '%d-%m-%Y').date()
        except Exception as e:
            print(f"Entrada inválida: {e}")
            sys.exit(1)
        res = calcular_juros(valor, venc)
        print(f"Valor original: {format_currency(res['valor'])}")
        print(f"Vencimento: {res['vencimento']}")
        print(f"Dias em atraso: {res['dias_atraso']}")
        print(f"Juros total (2.5% ao dia): {format_currency(res['juros'])}")
        print(f"Valor final: {format_currency(res['total'])}")


if __name__ == '__main__':
    cli()
