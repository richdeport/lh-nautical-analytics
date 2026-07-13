"""
Script 02 — Processamento de Custos de Importação
===================================================
Questão 3 do desafio LH Nautical.

Desaninha o campo historic_data do JSON e gera CSV
com schema: product_id, product_name, category, start_date, usd_price

Input:  data/custos_importacao.json
Output: outputs/custos_importacao.csv
"""

import json
import csv
from datetime import datetime

with open('data/custos_importacao.json') as f:
    data = json.load(f)

rows = []
for produto in data:
    for entrada in produto['historic_data']:
        data_fmt = datetime.strptime(entrada['start_date'], '%d/%m/%Y').strftime('%Y-%m-%d')
        rows.append({
            'product_id'  : produto['product_id'],
            'product_name': produto['product_name'],
            'category'    : produto['category'],
            'start_date'  : data_fmt,
            'usd_price'   : entrada['usd_price'],
        })

with open('outputs/custos_importacao.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['product_id','product_name','category','start_date','usd_price'])
    writer.writeheader()
    writer.writerows(rows)

print(f"✓ {len(rows)} entradas geradas → outputs/custos_importacao.csv")
