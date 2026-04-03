import pandas as pd
import glob
import os
from pathlib import Path


# 1. Defina o caminho da pasta
caminho_root = Path(__file__).parent
caminho_arquivo = caminho_root / 'aoi-pos-top-unida.csv'
arquivos = glob.glob(os.path.join(caminho_root, "*.csv"))

lista_df = []

for arquivo in arquivos:
    
    # O parâmetro skiprows=1 pula a primeira linha (index 0)
    # Se o arquivo original tinha cabeçalho na linha 1, agora a linha 2 será o novo cabeçalho
    df = pd.read_csv(arquivo)
    print(df)
    lista_df.append(df)

# Une todos os arquivos
df_final = pd.concat(lista_df, ignore_index=True)

# Salva o resultado
df_final.to_csv(caminho_arquivo, index=False)

print(f"União concluída! {len(arquivos)} arquivos processados pulando a primeira linha.")