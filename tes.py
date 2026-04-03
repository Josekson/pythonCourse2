import os
import uuid
from datetime import datetime

def disparar_impressao_loftware(seriais, nome_etiqueta, printer_id, assembly):
    # Configurações extraídas do seu JSON
    LABEL_PATH = r"\\BRMANM0LOFT01\labels\\"
    DROP_PATH = r"\\BRMANM0LOFT01\WDDrop\\"
    
    linhas = []
    
    for sn in seriais:
        linhas.extend([
            f"*FORMAT,{LABEL_PATH}{nome_etiqueta}",
            f"*PRINTERNUMBER,{printer_id}",
            "*QUANTITY,1",
            f"SERIALNO,{sn}",
            f"ASSEMBLYNO,{assembly}",
            "LABEL NAME,BOARDLABEL",
            "*PRINTLABEL",
            "" # Linha em branco separadora
        ])
    
    conteudo = "\n".join(linhas)
    
    try:
        # Gerar nome único para o arquivo .pas não conflitar na rede
        timestamp = datetime.now().strftime("%H%M%S")
        nome_arquivo = f"JOB_{timestamp}_{uuid.uuid4().hex[:5]}.pas"
        caminho_final = os.path.join(DROP_PATH, nome_arquivo)
        
        # Grava o arquivo na pasta de rede (Drop)
        with open(caminho_final, "w", encoding="utf-8") as f:
            f.write(conteudo)
            
        return True, f"Sucesso! Arquivo enviado: {nome_arquivo}"
    except Exception as e:
        return False, f"Falha ao acessar rede: {str(e)}"

# --- TESTE RÁPIDO ---
if __name__ == "__main__":
    lista_sn = ["ABC12345", "ABC12346"]
    # Substitua 'MINHA_ETIQUETA.LWL' pelo nome real do arquivo na pasta labels
    ok, msg = disparar_impressao_loftware(lista_sn, "ETIQUETA_NSRM.LWL", 1, "ASSY_99", r"C:\Temp") 
    print(msg)