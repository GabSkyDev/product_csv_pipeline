import pandas as pd

#1 - Carregamento da base de arquivos
df = pd.read_csv("base_exemplo_200_registros.csv")

print("Visão inicial dos dados:")
print(df.head())

# 2 - Verificação da qualidade dos dados
print("\nDados nulos por coluna:")
print(df.isnull().sum())

print("\nLinhas duplicadas: ")
print(df.duplicated().sum())

# 3 - Tratamento dos dados
df = df.drop_duplicates() # Remoção de duplicatas.

df['quantidade'] = df['quantidade'].fillna(0) # Adicionado o valor 0 em células com quantidades nulas.

df['preco'] = df['preco'].fillna(df['preco'].mean()) # Adicionando o valor médio em células com preços nulos para manter coerência das métricas.

# 4 - Criação de coluna que exiba total calculado
df['total'] = df['preco'] * df['quantidade']

# 5 - Apresentação de métricas simples
print("\n=== MAIORES CATEGORIAS ===")
print(df.groupby('categoria')['total'].sum())

# 6 - Armazenamento do dataset limpo
df.to_csv("base_200_registros_limpa.csv", index=False)
print("\nArquivo salvo com sucesso!")