def gerar_arquivo_impressao(
                            label='Samsung Pallet Large ECN 300.lwl',
                            printerNumber=48,
                            pallet="",
                            family="",
                            ecn="",
                            assembly="",
                            boxCount="",
                            capacity="",
                            quantity="",
                            pasta_destino="\\\\BRMANM0LOFT01\\SAPPrint"
                            ):

   
    linhas = []
   
 
    linhas.append(f"*FORMAT,\\\\BRMANM0LOFT01\\LABELS\\{label}")
    linhas.append(f"*PRINTERNUMBER,{printerNumber}")
    linhas.append(f"PALLETNUM,{pallet}")
    linhas.append(f"FAMILY,{family}")
    linhas.append(f"ECN,{ecn}")
    linhas.append(f"ASSEMBLYNO,{assembly}")
    linhas.append(f"BOXCOUNT,{boxCount}")
    linhas.append(f"CAPACITY,{capacity}")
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
                                label='Samsung Pallet Large ECN 300.lwl',
                                printerNumber=48,
                                pallet="SAMPALLET41221",
                                family="TITAN4-15-TOP",
                                ecn='GHW202602FA',
                                assembly='SMBA92-25698A',
                                boxCount=2,
                                capacity=24,
                                quantity=1,
                                pasta_destino="\\\\BRMANM0LOFT01\\SAPPrint"
                                )