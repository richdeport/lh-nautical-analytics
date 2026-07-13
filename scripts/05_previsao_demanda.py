"""
Script 05 — Previsão de Demanda (Baseline)
============================================
Questão 7 do desafio LH Nautical.

Modelo: Média Móvel dos últimos 7 dias (sem data leakage)
Produto: Motor de Popa Yamaha Evo Dash 155HP (id=54)
Treino: até 31/12/2023 | Teste: Janeiro/2024
Métrica: MAE — Mean Absolute Error

Input:  data/vendas_2023_2024.csv
Output: console (previsões + MAE)
"""

import csv
from datetime import date, timedelta
from collections import defaultdict

PRODUCT_ID   = 54
TREINO_FIM   = date(2023, 12, 31)
TESTE_INICIO = date(2024,  1,  1)
TESTE_FIM    = date(2024,  1, 31)
JANELA       = 7

def parse_date(s):
    from datetime import datetime
    for fmt in ('%Y-%m-%d', '%d-%m-%Y'):
        try: return datetime.strptime(s.strip(), fmt).date()
        except: pass
    return None

with open('data/vendas_2023_2024.csv') as f:
    vendas = list(csv.DictReader(f))

vendas_prod = defaultdict(float)
for v in vendas:
    if int(v['id_product']) == PRODUCT_ID:
        d = parse_date(v['sale_date'])
        if d: vendas_prod[d] += float(v['qtd'])

serie = {}
d = date(2023, 1, 1)
while d <= TREINO_FIM:
    serie[d] = vendas_prod.get(d, 0.0)
    d += timedelta(days=1)

previsoes = []
d = TESTE_INICIO
while d <= TESTE_FIM:
    window   = [serie.get(d - timedelta(days=i), 0.0) for i in range(1, JANELA + 1)]
    previsao = sum(window) / JANELA
    real     = vendas_prod.get(d, 0.0)
    previsoes.append({'data': d, 'previsao': round(previsao,2), 'real': real, 'erro': abs(previsao-real)})
    serie[d] = real
    d += timedelta(days=1)

mae = sum(p['erro'] for p in previsoes) / len(previsoes)

print(f"{'Data':<12} {'Previsão':>10} {'Real':>8} {'|Erro|':>8}")
print("-" * 42)
for p in previsoes:
    print(f"{str(p['data']):<12} {p['previsao']:>10.2f} {p['real']:>8.0f} {p['erro']:>8.2f}")
print(f"\nMAE: {mae:.4f} unidades/dia")
