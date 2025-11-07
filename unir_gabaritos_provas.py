import pandas as pd

# Caminhos dos arquivos
arquivo_provas = r"C:\Users\Ygor de Moraes\Downloads\Provas CFS\bancode provas\provas_cfs_completo.csv"
arquivo_gabaritos = r"C:\Users\Ygor de Moraes\Downloads\Provas CFS\Gabaritos\gabarito_2014_2025.csv"

# Lê os arquivos
df_provas = pd.read_csv(arquivo_provas)
df_gabaritos = pd.read_csv(arquivo_gabaritos)

# Faz o merge usando 'ano' e 'numero' como chaves
df_completo = df_provas.merge(df_gabaritos, on=['ano', 'numero'], how='left')

# Salva o arquivo final
arquivo_saida = r"C:\Users\Ygor de Moraes\Downloads\Provas CFS\bancode provas\provas_cfs_com_gabarito.csv"
df_completo.to_csv(arquivo_saida, index=False)

print(f"✓ Total de {len(df_completo)} questões")
print(f"✓ Questões com gabarito: {df_completo['gabarito'].notna().sum()}")
print(f"✓ Questões sem gabarito: {df_completo['gabarito'].isna().sum()}")
print(f"✓ Arquivo salvo em: {arquivo_saida}")