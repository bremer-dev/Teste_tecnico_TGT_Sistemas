import unittest
from decimal import Decimal
from datetime import date, timedelta

import sys
sys.path.insert(0, '.')

from main import calcular_comissoes, calcular_juros


class TestMain(unittest.TestCase):
    def test_comissao_limites(self):
        data = {'vendas': [
            {'vendedor': 'T', 'valor': 99.99},
            {'vendedor': 'T', 'valor': 100.00},
            {'vendedor': 'T', 'valor': 499.99},
            {'vendedor': 'T', 'valor': 500.00},
        ]}
        res = calcular_comissoes(data)
        vendas = res['T']['vendas']
        # comissões esperadas
        self.assertEqual(vendas[0]['comissao'], Decimal('0.00'))
        self.assertEqual(vendas[1]['comissao'], (Decimal('100.00') * Decimal('0.01')).quantize(Decimal('0.01')))
        self.assertEqual(vendas[2]['comissao'], (Decimal('499.99') * Decimal('0.01')).quantize(Decimal('0.01')))
        self.assertEqual(vendas[3]['comissao'], (Decimal('500.00') * Decimal('0.05')).quantize(Decimal('0.01')))

    def test_juros_zero_e_pos(self):
        hoje = date.today()
        valor = Decimal('1000')
        venc = hoje - timedelta(days=0)
        res = calcular_juros(valor, venc, hoje=hoje)
        self.assertEqual(res['juros'], Decimal('0.00'))

        venc = hoje - timedelta(days=10)
        res = calcular_juros(valor, venc, hoje=hoje)
        self.assertEqual(res['juros'], (valor * Decimal('0.025') * Decimal('10')).quantize(Decimal('0.01')))


if __name__ == '__main__':
    unittest.main()
