def gerar_arquivo_impressao(
                            boxNum,
                            label='Samsung Packout Lacre 200.lwl',
                            printerNumber=30,
                            quantity="1",
                            pasta_destino="\\\\BRMANM0LOFT01\\SAPPrint"
                            ):

   
    linhas = []


 
    linhas.append(f"*FORMAT,\\\\BRMANM0LOFT01\\LABELS\\{label}")
    linhas.append(f"*PRINTERNUMBER,{printerNumber}")
    linhas.append(f"BoxNum,{boxNum}")
    linhas.append(f"QUANTITY,{quantity}")
    linhas.append("*PRINTLABEL")
    linhas.append("") # Linha em branco para separar



    try:
        # Criamos um nome de arquivo único para não dar erro de "arquivo em uso"
        print(linhas)
        caminho_final = f"{pasta_destino}\impressao.pas"
       
        with open(caminho_final, 'w') as arquivo:
            arquivo.write('\n'.join(linhas))
        return True
    except Exception as e:
        print(f"Erro: {e}")
        return False
   
"""
O que você precisa para testar:
Saber o nome exato da etiqueta (labelName) que já existe no servidor.
 
Saber o número da impressora (printNumber) configurado no Loftware.
 
Ter acesso à pasta de rede ou local (LoftwareDropPath) onde o Loftware "caça" esses arquivos.
"""


if __name__=="__main__":

    gerar_arquivo_impressao(
                                label='Samsung Packout Lacre 200.lwl',
                                printerNumber=30,
                                boxNum="JAIRO",
                                quantity=1,
                                pasta_destino="\\\\BRMANM0LOFT01\\SAPPrint"
                                )