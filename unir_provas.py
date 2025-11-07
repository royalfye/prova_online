import pandas as pd
import glob
import os

# Caminho da pasta
caminho_pasta = r"C:\Users\Ygor de Moraes\Downloads\Provas CFS\bancode provas"

# Encontra todos os arquivos CSV na pasta
arquivos = sorted(glob.glob(os.path.join(caminho_pasta, 'prova_cfs_*.csv')))

# Lê e concatena todos os arquivos
df_completo = pd.concat([pd.read_csv(arquivo) for arquivo in arquivos], ignore_index=True)

# Salva o resultado na mesma pasta
arquivo_saida = os.path.join(caminho_pasta, 'provas_cfs_completo.csv')
df_completo.to_csv(arquivo_saida, index=False)

print(f"✓ {len(arquivos)} arquivos unidos")
print(f"✓ Total de {len(df_completo)} questões")
print(f"✓ Arquivo salvo em: {arquivo_saida}")