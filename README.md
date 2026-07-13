# ⚓ LH Nautical — Desafio de Análise de Dados

Dashboard interativo e pipeline completo de análise de dados para a **LH Nautical**, empresa fictícia de varejo de peças e acessórios para embarcações.

> Projeto desenvolvido como desafio técnico cobrindo as frentes de **Engenharia de Dados, SQL, Análise Exploratória, Previsão de Demanda e Sistema de Recomendação**.

---

## 🚀 Demo

Abra o arquivo [`lh_nautical_dashboard.html`](lh_nautical_dashboard.html) diretamente no navegador — sem dependências, sem instalação.

---

## 📁 Estrutura do Projeto

```
lh-nautical-analytics/
│
├── lh_nautical_dashboard.html   # Dashboard interativo (HTML puro)
│
├── data/                        # Dados brutos (inputs)
│   ├── vendas_2023_2024.csv     # Histórico de vendas
│   ├── produtos_raw.csv         # Catálogo de produtos (bruto)
│   ├── custos_importacao.json   # Custos em USD (aninhado)
│   └── clientes_crm.json        # Base de clientes
│
├── scripts/                     # Pipeline de análise em Python
│   ├── 01_normalizar_produtos.py    # Limpeza e padronização de categorias
│   ├── 02_processar_custos.py       # Desaninhamento do JSON de custos
│   ├── 03_analise_prejuizo.py       # Cruzamento vendas × custo × PTAX
│   ├── 04_analise_clientes.py       # Identificação de clientes fiéis
│   ├── 05_previsao_demanda.py       # Baseline de média móvel (MM7)
│   └── 06_recomendacao.py           # Sistema de recomendação (cosseno)
│
└── outputs/                     # Resultados gerados
    ├── produtos_normalizados.csv
    ├── custos_importacao.csv
    ├── analise_prejuizo_por_produto.csv
    └── clientes_fieis.csv
```

---

## 📊 O que o Dashboard cobre

| Aba | Conteúdo |
|-----|----------|
| **Visão Geral** | KPIs consolidados e principais achados |
| **Qualidade dos Dados** | Diagnóstico campo a campo, percentis, formato de datas |
| **Análise de Prejuízo** | Cruzamento custo USD × PTAX × receita BRL |
| **Clientes Fiéis** | Ranking por ticket médio com critério de diversidade |
| **Calendário** | Média de vendas por dia da semana (com zeros) |
| **Previsão** | Baseline MM7 vs real — Janeiro/2024 |
| **Recomendação** | Similaridade de cosseno — item-based CF |

---

## 🛠️ Como executar os scripts

```bash
# Pré-requisitos
pip install pandas numpy

# Executar na ordem (a partir da raiz do projeto)
python scripts/01_normalizar_produtos.py
python scripts/02_processar_custos.py
python scripts/03_analise_prejuizo.py
python scripts/04_analise_clientes.py
python scripts/05_previsao_demanda.py
python scripts/06_recomendacao.py
```

---

## 🔍 Principais Achados

### 💸 Prejuízo Financeiro
- **62% das transações** foram realizadas abaixo do custo de importação
- **Produto ID 72** é o caso mais crítico: **63,1% de perda relativa** sobre a receita
- Metodologia: `custo_brl = usd_price × PTAX_venda_do_dia × qtd`
- Câmbio: PTAX de venda do Banco Central (SGS 10813), com fallback para último dia útil

### 👥 Clientes Fiéis
- **10 clientes** atendem ao critério elite: ticket médio alto + compras em 3+ categorias
- **Cliente ID 47** lidera com ticket médio de **R$ 336.859**
- Categoria dominante entre os fiéis: **Propulsão** (6.030 itens)

### 📅 Sazonalidade Semanal
- **Domingo** é o pior dia: média de **R$ 3,32M/dia**
- **Sexta-feira** é o melhor: **R$ 3,72M/dia**
- Correção aplicada: dimensão de calendário com zeros para dias sem venda

### 📈 Previsão de Demanda
- Produto: Motor de Popa Yamaha Evo Dash 155HP (id=54)
- Modelo: Média Móvel 7 dias | **MAE = 0,9954 unidades/dia**
- Limitação: modelo previu 0 no pico de 11 unidades (21/01) — demanda intermitente
- Recomendação: método de **Croston** para produtos esparsos

### 🔗 Recomendação de Produtos
- Referência: GPS Garmin Vortex Maré Drift (id=27)
- Maior similaridade: **Motor de Popa Volvo Magnum 276HP** (cosseno = 0,8696)
- Matriz 49 × 150 com 73,6% de densidade

---

## 🧰 Stack Técnica

- **Python 3** — pandas, numpy
- **SQL** — CTEs, Window Functions, LEFT JOIN, COALESCE
- **HTML/CSS/JS** — Chart.js, dashboard single-file sem dependências externas
- **Estatística** — IQR, MAE, Similaridade de Cosseno, Média Móvel

---

## 📝 Licença

Projeto desenvolvido para fins de portfólio. Dados fictícios gerados para o desafio.
