import pandas as pd
from pathlib import Path
import numpy as np

# Silencia avisos de versões futuras
pd.set_option('future.no_silent_downcasting', True)


ROOT_PATH = Path(__file__).parent
files = [file.name for file in ROOT_PATH.iterdir() if file.suffix == ".xlsx" and not file.name.startswith("~$")]
files.sort()

fileOld = ROOT_PATH / files[0]
fileCurrent = ROOT_PATH / files[1]

try:
    # 1. Lemos o arquivo novo completo a partir da linha 2 (header=1)
    # Isso garante que o dfFull dite o tamanho e a estrutura do resultado
    dfFull = pd.read_excel(fileCurrent, header=1).fillna(0)
    
    # 2. Lemos os intervalos de comparação a partir da linha 2
    # Conforme sua regra: Old(K:AG) e Current(J:AF)
    dfOld_comp = pd.read_excel(fileOld, usecols="K:AG", header=1).replace('-', 0).fillna(0)
    dfCurrent_comp = pd.read_excel(fileCurrent, usecols="J:AF", header=1).replace('-', 0).fillna(0)

    # 3. Alinhamento: O dfOld se adapta ao número de linhas do dfCurrent_comp
    dfOld_alinhado = dfOld_comp.reindex(index=dfCurrent_comp.index).fillna(0)

    # 4. Função de Destaque
    def apply_highlights(data):
        style_df = pd.DataFrame('', index=data.index, columns=data.columns)
        
        # Converte as fatias de comparação para numérico (ignora textos e trata '-' como 0)
        curr_vals = dfCurrent_comp.apply(pd.to_numeric, errors='coerce').fillna(0).values
        old_vals = dfOld_alinhado.apply(pd.to_numeric, errors='coerce').fillna(0).values

        # Lógica de PCP:
        # ATRASO: Semana Nova > Semana Antiga (empurrou a produção para frente)
        # ADIANTAMENTO: Semana Nova < Semana Antiga (puxou a produção para antes)
        atraso_mask = (curr_vals > old_vals) & (old_vals != 0)
        adianto_mask = (curr_vals < old_vals) & (curr_vals != 0)
        
        col_start_index = 9 # Coluna J
        
        for r in range(curr_vals.shape[0]):
            for c in range(curr_vals.shape[1]):
                target_col = col_start_index + c
                if r < len(style_df) and target_col < len(style_df.columns):
                    
                    # Estilo para ATRASO (Vermelho/Rosa)
                    if atraso_mask[r, c]:
                        style_df.iloc[r, target_col] = 'background-color: #FFC7CE; color: #9C0006; font-weight: bold'
                    
                    # Estilo para ADIANTAMENTO (Verde)
                    elif adianto_mask[r, c]:
                        style_df.iloc[r, target_col] = 'background-color: #C6EFCE; color: #006100; font-weight: bold'
                        
        return style_df

    # 5. Gerar o Style e Salvar
    df_styled = dfFull.style.apply(apply_highlights, axis=None)
    
    output_file = ROOT_PATH / "RESULTADO_FINAL_HIGHLIGHT.xlsx"
    
    # Salvamos sem o índice lateral
    df_styled.to_excel(output_file, engine='openpyxl', index=False)

    print(f"✅ Comparação concluída com header=1!")
    print(f"Arquivo gerado: {output_file.name}")

except Exception as e:
    print(f"❌ Erro: {e}")
