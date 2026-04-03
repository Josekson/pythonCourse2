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
        
        # Comparação matricial pura (ignora nomes de colunas, foca nos valores)
        diff_mask = (dfCurrent_comp.values != dfOld_alinhado.values)
        
        style_config = 'background-color: yellow; color: red; font-weight: bold'
        
        # No dfFull (lido com header=1), a coluna J é o índice 9
        col_start_index = 9 
        
        # Varre a máscara de diferenças e aplica o estilo no dfFull
        for r in range(diff_mask.shape[0]):
            for c in range(diff_mask.shape[1]):
                if diff_mask[r, c]:
                    # Garante que não tente pintar fora dos limites do DataFrame
                    if r < len(style_df) and (col_start_index + c) < len(style_df.columns):
                        style_df.iloc[r, col_start_index + c] = style_config
                    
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