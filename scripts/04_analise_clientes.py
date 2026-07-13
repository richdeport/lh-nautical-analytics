"""
Script 04 — Análise de Clientes Fiéis
=======================================
Questão 5 do desafio LH Nautical.

Identifica os 10 clientes de elite com:
  - Ticket Médio mais alto
  - Compras em 3+ categorias distintas (diversidade)

Input:  data/vendas_2023_2024.csv | data/produtos_raw.csv
Output: outputs/clientes_fieis.csv
"""

import csv, unicodedata, re
from collections import defaultdict

def classificar_categoria(raw):
    t = re.sub(r'\s+', '', str(raw).strip())
    t = unicodedata.normalize('NFKD', t).encode('ascii','ignore').decode('ascii').lower()
    if re.search(r'eletr', t): return 'eletrônicos'
    if re.search(r'propul|prop', t): return 'propulsão'
    if re.search(r'ancor|encor', t): return 'ancoragem'
    return 'indefinido'

with open('data/produtos_raw.csv') as f:
    produto_cat = {int(p['code']): classificar_categoria(p['actual_category'])
                   for p in csv.DictReader(f)}

with open('data/vendas_2023_2024.csv') as f:
    vendas = list(csv.DictReader(f))

clientes = defaultdict(lambda: {'fat': 0.0, 'freq': 0, 'cats': set(), 'cat_qtd': defaultdict(float)})
for v in vendas:
    cid = int(v['id_client'])
    pid = int(v['id_product'])
    cat = produto_cat.get(pid, 'indefinido')
    clientes[cid]['fat']  += float(v['total'])
    clientes[cid]['freq'] += 1
    clientes[cid]['cats'].add(cat)
    clientes[cid]['cat_qtd'][cat] += float(v['qtd'])

fieis = [(cid, d['fat']/d['freq'], len(d['cats']), d)
         for cid, d in clientes.items() if len(d['cats']) >= 3]
fieis.sort(key=lambda x: (-x[1], x[0]))
top10 = fieis[:10]

print("Top 10 Clientes Fiéis:")
print(f"{'ID':>6} {'Ticket Médio':>16} {'Diversidade':>12}")
for cid, ticket, div, _ in top10:
    print(f"{cid:>6} R${ticket:>14,.2f} {div:>12} cats")

cat_total = defaultdict(float)
for _, _, _, d in top10:
    for cat, qtd in d['cat_qtd'].items():
        cat_total[cat] += qtd

print(f"\nCategoria mais vendida (Top 10): {max(cat_total, key=cat_total.get)}")
print(f"  {dict(sorted(cat_total.items(), key=lambda x: -x[1]))}")

rows = [{'id_cliente': cid, 'faturamento_total': round(d['fat'],2),
         'frequencia': d['freq'], 'ticket_medio': round(ticket,2),
         'diversidade': div}
        for cid, ticket, div, d in top10]

with open('outputs/clientes_fieis.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['id_cliente','faturamento_total','frequencia','ticket_medio','diversidade'])
    w.writeheader(); w.writerows(rows)
print("\n✓ Salvo em outputs/clientes_fieis.csv")
