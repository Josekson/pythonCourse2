import pandas as pd
from pathlib import Path

ROOT_PATH = Path(__file__).parent
AOI_PATH = ROOT_PATH / "aoi-pos-bot-unida.xlsx"
PCB_PATH = ROOT_PATH / "pcbLavagem_MaisNovo_pMaisAntigo_correto.xlsx"

OUTPUT_PATH = ROOT_PATH / "PCB_com_colunas_AOI2.xlsx"

# Lê o PCB inteiro (todas as colunas)
df_pcb = pd.read_excel(PCB_PATH)

# Lê do AOI só o necessário
aoi_cols = [
    "serialnumber",
    "routestepname",
    "startdatetime",
    "enddatetime",
    "arrivaldatetime",
    "lastupdated",
]
df_aoi = pd.read_excel(AOI_PATH, usecols=aoi_cols)

# Padroniza serialnumber (evita mismatch por espaços/tipo)
df_pcb["serialnumber"] = df_pcb["serialnumber"].astype(str).str.strip()
df_aoi["serialnumber"] = df_aoi["serialnumber"].astype(str).str.strip()

# Garante que as colunas de data fiquem datetime (se já vierem, ok)
date_cols = ["startdatetime", "enddatetime", "arrivaldatetime", "lastupdated"]
for c in date_cols:
    df_aoi[c] = pd.to_datetime(df_aoi[c], errors="coerce")

# Merge: mantém todas as linhas do PCB e adiciona colunas do AOI quando existir serial
df_final = df_pcb.merge(df_aoi, on="serialnumber", how="left")

# Exporta: mantém datas como datetime no Excel; faltantes viram célula vazia (NaN/NaT)
df_final.to_excel(OUTPUT_PATH, index=False)

print(f"Planilha gerada: {OUTPUT_PATH}")
print(f"Linhas (igual PCB): {len(df_final)}")
