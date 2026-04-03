import pandas as pd
from pathlib import Path
import numpy as np
from typing import TYPE_CHECKING





def executar_comparacao(fileName1,fileName2):
    ROOT_PATH = Path(fileName1).parent
    # Silencia avisos de versões futuras
    pd.set_option('future.no_silent_downcasting', True)

    
    files = sorted([fileName1,fileName2 ])

    fileOld = files[0] # W07
    print('fileOldPath',fileOld)
    fileCurrent = files[1] # W08
    print('fileCurrentPath',fileCurrent)
    try:
        # 1. Lemos o arquivo novo completo (Base visual)
        dfFull = pd.read_excel(fileCurrent, header=1).fillna(0)
        
        # 2. Lemos os intervalos de comparação INCLUINDO a Coluna C (Material)
        # No Excel: Coluna C é Material. K:AG (Old) e J:AF (Current)
        dfOld_comp = pd.read_excel(fileOld, usecols="C,K:AG", header=1).replace('-', 0).fillna(0)
        dfCurrent_comp = pd.read_excel(fileCurrent, usecols="C,J:AF", header=1).replace('-', 0).fillna(0)

        # 3. ALINHAMENTO POR MATERIAL (O "PROCV" do Python)
        # Criamos um DataFrame que contém a ordem de materiais do arquivo novo
        # e busca os valores correspondentes no arquivo antigo
        dfOld_alinhado = pd.merge(
            dfCurrent_comp[['Material']], 
            dfOld_comp, 
            on='Material', 
            how='left'
        ).fillna(0)

        # Removemos a coluna Material para a comparação ficar apenas com os números
        # e garantimos que ambos tenham a mesma ordem e quantidade de colunas
        comp_novo = dfCurrent_comp.drop(columns=['Material']).apply(pd.to_numeric, errors='coerce').fillna(0).round(2)
        comp_antigo = dfOld_alinhado.drop(columns=['Material']).apply(pd.to_numeric, errors='coerce').fillna(0).round(2)

        # 4. Função de Destaque
        def apply_highlights(data):
            style_df = pd.DataFrame('', index=data.index, columns=data.columns)
            
            # Comparamos as matrizes de valores já alinhadas por Material
            diff_mask = (comp_novo.values != comp_antigo.values)
            
            style_config = 'background-color: yellow; color: red; font-weight: bold'
            col_start_index = 9  # Coluna J no dfFull
            
            for r in range(diff_mask.shape[0]):
                for c in range(diff_mask.shape[1]):
                    if diff_mask[r, c]:
                        # Pintamos a célula correspondente no dfFull
                        if r < len(style_df) and (col_start_index + c) < len(style_df.columns):
                            style_df.iloc[r, col_start_index + c] = style_config
                        
            return style_df

        # 5. Gerar e Salvar
        df_styled = dfFull.style.apply(apply_highlights, axis=None)
        output_file = ROOT_PATH / "RESULTADO_FINAL_ESTATICO.xlsx"
        df_styled.to_excel(output_file, engine='openpyxl', index=False)

        print(f"✅ Sucesso! Materiais alinhados pela Coluna C.")
        print(f"Comparação: {fileOld} (K:AG) vs {fileCurrent} (J:AF)")
        return True
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False