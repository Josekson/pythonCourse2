import polars as pl
import os
from pathlib import Path


caminho_root = Path(__file__).parent
caminho_arquivo = caminho_root / 'aoi-unida.csv'
# O scan_csv não carrega o arquivo na memória imediatamente
df = pl.scan_csv(caminho_arquivo)

# Seleciona as colunas e remove duplicatas de forma preguiçosa (lazy)
df_unique = df.unique(subset=["wipid", "serialnumber"],keep="first")
# Executa e salva o resultado
df_unique.sink_csv("resultado_unico.csv")