# 📄 Pipeline — Qualidade e Análise de Dados (Python + Pandas)

## 1. Objetivo
Realizar um processo simples de ETL (Extract, Transform, Load) em uma base de vendas criada manualmente, com foco em:
- Identificação e tratamento de nulos
- Remoção de duplicidades
- Criação de colunas derivadas
- Geração de métricas básicas
- Produção de um dataset final limpo

## 2. Fonte de dados
Arquivo: `vendas.csv`
Registros: 200 linhas

### Colunas:
- id
- produto
- categoria
- preco
- quantidade
- data

## 3. Diagnóstico Inicial (Data Quality)
- Valores nulos
- Linhas duplicadas
- Necessidade de padronização para permitir cálculos

## 4. Tratamento dos Dados (Cleaning)
### Remoção de duplicidades
```python
df = df.drop_duplicates()
```

### Tratamento de valores nulos
- ```quantidade```: preenchida com 0 → ausência significa “sem movimentação”
- ```preco```: preenchido com a média da coluna

```python
df['quantidade'] = df['quantidade'].fillna(0)
df['preco'] = df['preco'].fillna(df['preco'].mean())
```

### Criação de coluna derivada
```python
df["total"] = df["preco"] * df["quantidade"]
```

### Geração do arquivo final
```python
df.to_csv("vendas_limpo.csv", index=False)
```

## 5. Análises realizadas

### Total geral de vendas
#### R$ 35.827,43

### Total por categoria
- Bebidas — R$ 7.214,86
- Laticínios — R$ 8.539,46
- Mercearia — R$ 19.811,11
- Padaria — R$ 262,00

### Produto com maior volume de vendas
- Categoria com maior total: Mercearia
- Total vendido na categoria: R$ 19.811,11

## 6. Conclusões
- O tratamento resolveu todos os problemas de duplicidade e completou os dados faltantes.
- A base final está consistente e pronta para análises ou visualização em ferramentas como Power BI.
- As técnicas aplicadas refletem rotinas típicas de BI, como revisão de qualidade, limpeza, criação de métricas e documentação.
- O processo demonstra domínio de Python, Pandas e conceitos fundamentais de modelagem e qualidade de dados.

## 7. Arquivos Gerados
[base_exemplo_200_registros.csv](./base_exemplo_200_registros.csv) — base original

[base_200_registros_limpa.csv](./base_200_registros_limpa.csv) — base tratada

[script.py](./script.py) — script de ETL e métricas
