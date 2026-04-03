from utils import *
from pop_ups import *
from pathlib import Path
from datetime import datetime
import shutil
from time import sleep


init_int_dict = {
    f"FT_RDG_TOPT02_{getDateToday()}_01.csv":0,
    f"BT_RDG_TOPT01_{getDateToday()}_01.csv":0,
    f"DL_RDG_TOPJ20_{getDateToday()}_01.csv":0,
    f"DL_RDG_TOPJ20_{getDateToday()}_02.csv":0,
    f"DL_RDG_TOPJ20_{getDateToday()}_03.csv":0,
    f"DL_RDG_TOPJ20_{getDateToday()}_04.csv":0,
    f"DL_RDG_TOPJ20_{getDateToday()}_05.csv":0,
    f"DL_RDG_TOPJ20_{getDateToday()}_06.csv":0,
    f"DL_RDG_TOPJ20_{getDateToday()}_07.csv":0,
    f"DL_RDG_TOPJ20_{getDateToday()}_08.csv":0,
    f"_SMD_FT_TOP20_{getDateToday()}_01.csv":0,
    f"_SMD_FT_TOP20_{getDateToday()}_02.csv":0,
    f"_SMD_FT_TOP20_{getDateToday()}_03.csv":0,
    f"_SMD_FT_TOP20_{getDateToday()}_04.csv":0,
    f"_SMD_FT_TOP20_{getDateToday()}_05.csv":0,
    f"_SMD_FT_TOP20_{getDateToday()}_06.csv":0,
}

allTests_dict = {
    f"FT_RDG_TOPT02_{getDateToday()}_01.csv":None,
    f"BT_RDG_TOPT01_{getDateToday()}_01.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_01.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_02.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_03.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_04.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_05.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_06.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_07.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_08.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_01.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_02.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_03.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_04.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_05.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_06.csv":None,
}
allTestsLength_dict = {
    f"FT_RDG_TOPT02_{getDateToday()}_01.csv":None,
    f"BT_RDG_TOPT01_{getDateToday()}_01.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_01.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_02.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_03.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_04.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_05.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_06.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_07.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_08.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_01.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_02.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_03.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_04.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_05.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_06.csv":None,
}
cache_allTestsLength_dict = {
    f"FT_RDG_TOPT02_{getDateToday()}_01.csv":None,
    f"BT_RDG_TOPT01_{getDateToday()}_01.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_01.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_02.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_03.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_04.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_05.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_06.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_07.csv":None,
    f"DL_RDG_TOPJ20_{getDateToday()}_08.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_01.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_02.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_03.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_04.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_05.csv":None,
    f"_SMD_FT_TOP20_{getDateToday()}_06.csv":None,
}




def getContentFile(address,copieAddress):
    shutil.copy(address,copieAddress)
    global allTests_dict,allTestsLength
    with open(copieAddress,'r',encoding='utf-8') as f:
        content = f.read()
    allTests_dict[address[-29:]] = content.split("#INIT\n")[1:]
    allTestsLength_dict[address[-29:]] = len(allTests_dict[address[-29:]])


print("LENDO PARÂMETROS INICIAIS")
content = configRead()
if content is False:
    alerta_temporario_fail("Erro ao ler arquivo CONFIG")
    raise Exception("Erro ao ler arquivo CONFIG")
print("PARÂMETROS LIDOS COM SUCESSO!!")

RESOURCE = content["resource"]
STEPNAME = content["stepname"]
CUSTOMER = content["customer"]
LOGPATH = content["logpath"]
USERNAME = content["username"]
PASSWORD = content["password"]
DL_PATTERN = content["dl_pattern"]
BT_PATTERN = content["bt_pattern"]
FT_PATTERN = content["ft_pattern"]
IN_LINE = content["in_line"]
STATE_FILE = content["state_file"]
PROCESSED_LOG_PATH = content["processedlogpath"]


print("CONECTANDO AO JEMSTS...")
token = get_token(USERNAME,PASSWORD)
if token is False:
    alerta_temporario_fail("ERRO AO CONECTAR-SE AO JEMSTS")
    raise Exception("ERRO AO CONECTAR-SE AO JEMSTS")
LastTokenTime = datetime.now().timestamp()
print("CONECTADO AO JEMSTS COM SUCESSO!")

print("Criando pasta senão existir")



# O atributo .parent retorna o diretório acima
resultado = Path(STATE_FILE).parent

resultado.mkdir(exist_ok=True,parents=True)

#arquivo de log do teste
fileName_ = fileName(STEPNAME)
pathLog = Path(LOGPATH).joinpath(fileName_)
pathLogStr = str(pathLog)

if STEPNAME == "DL":
    pathLogArray = [pathLogStr.replace("_01.csv", f"_0{i}.csv") for i in range(1, 9)]
elif STEPNAME == "IN LINE TEST":
    pathLogArray = [pathLogStr.replace("_01.csv", f"_0{i}.csv") for i in range(1, 7)]
else:
    pathLogArray = [pathLogStr]


#arquivo copiado para trabalhar
pathLogArrayCopied = [str(Path('C:/JABIL/LOG') / Path(paths.replace(".csv","_temp.csv")).name) 
                      for paths in 
                      pathLogArray]


#dataModified = pathLog.stat().st_mtime

if STEPNAME == 'DL':
    for index in range(1,len(pathLogArray)+1):
        if checkIfIniFileExist(f"{STATE_FILE}_{STEPNAME}_{index}.ini"):
            init_int_dict[f"DL_RDG_TOPJ20_{getDateToday()}_0{index}.csv"] = state if (state := readState(f"{STATE_FILE}_{STEPNAME}_{index}.ini",STEPNAME)) is not False else 0

elif STEPNAME == 'BT':
    if checkIfIniFileExist(f"{STATE_FILE}_{STEPNAME}_1.ini"):
        init_int_dict[f"BT_RDG_TOPT01_{getDateToday()}_01.csv"] = state if (state := readState(f"{STATE_FILE}_{STEPNAME}_1.ini",STEPNAME)) is not False else 0


elif STEPNAME == 'IN LINE TEST':
    for index in range(1,len(pathLogArray)+1):
        if checkIfIniFileExist(f"{STATE_FILE}_{STEPNAME}_{index}.ini"):
            init_int_dict[f"_SMD_FT_TOP20_{getDateToday()}_0{index}.csv"] = state if (state := readState(f"{STATE_FILE}_{STEPNAME}_{index}.ini",STEPNAME)) is not False else 0


else:
    if checkIfIniFileExist(f"{STATE_FILE}_{STEPNAME}_1.ini"):
        init_int_dict[f"FT_RDG_TOPT02_{getDateToday()}_01.csv"] = state if (state := readState(f"{STATE_FILE}_{STEPNAME}_1.ini",STEPNAME)) is not False else 0


while True:
    for index in range(len(pathLogArray)):
        try:
            if arquivo_utilizavel(pathLogArray[index]):
                getContentFile(pathLogArray[index],pathLogArrayCopied[index])

            else:
                print("ESPERANDO ARQUIVO FICAR ÚTIL.")
                sleep(2)
                continue

        except Exception as e:
            print(pathLogArrayCopied[index])
            print(f"NÃO EXISTE ARQUIVO {pathLogArray[index]}")
            print("Aguardando arquivo...")
            print(e)
            sleep(4)
            continue

        if (cache_allTestsLength_dict[pathLogArray[index][-29:]] != allTestsLength_dict[pathLogArray[index][-29:]]) and (init_int_dict[pathLogArray[index][-29:]] != allTestsLength_dict[pathLogArray[index][-29:]]):
            for i in range(init_int_dict[pathLogArray[index][-29:]],allTestsLength_dict[pathLogArray[index][-29:]]):
                singleTest = allTests_dict[pathLogArray[index][-29:]][i]
                dados = extrair_dados(singleTest)
                print(dados)
                if dados["result"] == "PASS":
                    print("ENVIANDO PASS AO MES")
                    if sendPass2Mes(dados["serial"],token,RESOURCE,STEPNAME,dados["jig"]):
                        alerta_temporario("PLACA ENVIADA AO MES COM SUCESSO!")
                        print("PLACA ENVIADA AO MES COM SUCESSO!")
                    else:
                        alerta_temporario_fail("FALHA AO ENVIAR!!!!")
                        print("FALHA AO ENVIAR!!!!")
                else:
                    print("ENVIANDO FAIL AO MES")
                    if sendFail2Mes(dados["serial"],token,RESOURCE,dados["failitem"],STEPNAME,dados["jig"]):
                        alerta_temporario("PLACA COM FALHA ENVIADA AO MES COM SUCESSO!")
                        print("PLACA ENVIADA AO MES COM SUCESSO!")
                    else:
                        alerta_temporario_fail("FALHA AO ENVIAR!!!!")
                        print("FALHA AO ENVIAR!!!!")
                print("==================================================")

            
            str_allTestsLength = str(allTestsLength_dict[pathLogArray[index][-29:]])
            #text += f"{getDateToday()}-{STEPNAME}-{dados["jig"]}-{str_allTestsLength}"
            writeState(getDateToday(),str_allTestsLength,STEPNAME,f"{STATE_FILE}_{STEPNAME}_{dados['jig']}.ini",f'{dados["jig"]}')
            init_int_dict[pathLogArray[index][-29:]] += 1
            #init_int = state if (state := readState(STATE_FILE,STEPNAME)) is not False else AlertaPulsanteManual("Erro ao ler State CONFIG")
            cache_allTestsLength_dict[pathLogArray[index][-29:]] = allTestsLength_dict[pathLogArray[index][-29:]]

        print(f"=================ESPERANDO NOVO(S) TESTE(S) para {pathLogArray[index]}=================")
        currentTime = datetime.now().timestamp()

        if (LastTokenTime - currentTime) > 21600:
            token = get_token(USERNAME,PASSWORD)
            if token is False:
                alerta_temporario_fail("ERRO AO CONECTAR-SE AO JEMSTS")
                raise Exception("ERRO AO CONECTAR-SE AO JEMSTS")
            LastTokenTime = currentTime

    sleep(4)