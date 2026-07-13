"""
Script 06 — Sistema de Recomendação (Item-Based CF)
=====================================================
Questão 8 do desafio LH Nautical.

Método: Similaridade de Cosseno sobre matriz binária Usuário × Produto
Produto de referência: GPS Garmin Vortex Maré Drift (id=27)

Input:  data/vendas_2023_2024.csv | data/produtos_raw.csv
Output: Top 5 produtos similares no console

Bibliotecas: pandas, numpy
"""

import pandas as pd
import numpy as np
import csv

PRODUTO_REF = 27

with open('data/vendas_2023_2024.csv') as f:
    vendas = list(csv.DictReader(f))
with open('data/produtos_raw.csv') as f:
    produto_nome = {int(p['code']): p['name'] for p in csv.DictReader(f)}

# Matriz binária Usuário × Produto
interacoes = set((int(v['id_client']), int(v['id_product'])) for v in vendas)
clientes = sorted(set(c for c,_ in interacoes))
produtos  = sorted(set(p for _,p in interacoes))
c_idx = {c:i for i,c in enumerate(clientes)}
p_idx = {p:i for i,p in enumerate(produtos)}

M = np.zeros((len(clientes), len(produtos)), dtype=np.float32)
for c, p in interacoes:
    M[c_idx[c], p_idx[p]] = 1.0

print(f"Matriz: {M.shape[0]} clientes × {M.shape[1]} produtos | densidade: {M.mean()*100:.1f}%")

# Similaridade de Cosseno produto × produto
Mt = M.T
normas = np.linalg.norm(Mt, axis=1, keepdims=True)
normas[normas == 0] = 1e-10
Mt_norm = Mt / normas
sim = Mt_norm @ Mt_norm.T

ref_idx = p_idx[PRODUTO_REF]
sims    = sim[ref_idx]
ranking = [(pid, produto_nome.get(pid, f'id={pid}'), sims[i])
           for i, pid in enumerate(produtos) if pid != PRODUTO_REF]
ranking.sort(key=lambda x: -x[2])

print(f"\nTop 5 similares ao '{produto_nome[PRODUTO_REF]}':\n")
print(f"{'Rank':<5} {'id':>4}  {'Produto':<50} {'Similaridade':>12}")
print("-" * 75)
for rank, (pid, nome, sim_val) in enumerate(ranking[:5], 1):
    print(f"{rank:<5} {pid:>4}  {nome:<50} {sim_val:>12.4f}")
