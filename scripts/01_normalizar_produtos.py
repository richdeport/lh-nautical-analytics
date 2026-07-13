"""
Script 01 — Normalização de Produtos
======================================
Questão 2 do desafio LH Nautical.

Tarefas:
  - Padroniza nomes de categorias (eletrônicos, propulsão, ancoragem)
  - Converte valores para tipos numéricos
  - Remove duplicatas

Input:  data/produtos_raw.csv
Output: outputs/produtos_normalizados.csv
"""

import pandas as pd
import unicodedata
import re

def classificar_categoria(raw: str) -> str:
    texto = str(raw).strip()
    texto = re.sub(r'\s+', '', texto)
    texto = unicodedata.normalize('NFKD', texto)
    texto = texto.encode('ascii', 'ignore').decode('ascii').lower()
    if re.search(r'eletr', texto):   return 'eletrônicos'
    if re.search(r'propul|prop', texto): return 'propulsão'
    if re.search(r'ancor|encor', texto): return 'ancoragem'
    return 'indefinido'

# ── Carregar
df = pd.read_csv('data/produtos_raw.csv')
print(f"Linhas originais: {len(df)}")

# ── Parte 1: categorias
df['category'] = df['actual_category'].apply(classificar_categoria)
df = df.drop(columns=['actual_category'])
print("Distribuição de categorias:", df['category'].value_counts().to_dict())

# ── Parte 2: tipos numéricos
df['price'] = df['price'].astype(str).str.replace('R$', '', regex=False).str.strip().astype(float)
df['code']  = pd.to_numeric(df['code'], errors='coerce').astype('Int64')

# ── Parte 3: duplicatas
antes = len(df)
df = df.drop_duplicates()
print(f"Duplicatas removidas: {antes - len(df)} | Linhas finais: {len(df)}")

df.to_csv('outputs/produtos_normalizados.csv', index=False)
print("✓ Salvo em outputs/produtos_normalizados.csv")
