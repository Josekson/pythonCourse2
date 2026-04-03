from datetime import datetime
import requests
import urllib3
from pathlib import Path
import re
from dotenv import load_dotenv
import os
import csv

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


'''allTests = None
allTestsLength = None
cache_allTestsLength = None'''

BASE_URL = "https://man-prd.jemsms.corp.jabil.org/api-external-api/" 

PADROES = {
    'serial': r'P/N\s*:\s*([^\r\n]+)',
    'jig': r'JIG\s*:\s*([^\r\n]+)',
    'result': r'RESULT\s*:\s*([^\r\n]+)',
    'failitem': r'FAILITEM\s*:\s*([^\r\n]+)'
}

def getDateToday():
    data_hoje = datetime.today().strftime("%Y%m%d")
    data_hoje_str = str(data_hoje)
    return data_hoje_str

def configRead():
    try:
        load_dotenv()
        content = {
            "resource":os.getenv("ResourceName").strip(),
            "stepname":os.getenv("StepName").strip(),
            "customer":os.getenv("Customer").strip(),
            "logpath":os.getenv("LogPath").strip(),
            "statefile":os.getenv("StateFile").strip(),
            "username":os.getenv("User").strip(),
            "password":os.getenv("Password").strip(),
            "dl_pattern":os.getenv("DL_Pattern").strip(),
            "bt_pattern":os.getenv("BT_Pattern").strip(),
            "ft_pattern":os.getenv("FT_Pattern").strip(),
            "in_line":os.getenv("IN_Line").strip(),
            "state_file":os.getenv("StateFile").strip(),
            "processedlogpath":os.getenv("ProcessedLogPath").strip()
        }
        
        return content
    except Exception:
        return False

def fileName(stepname):
    data = {

        "DL":f"{configRead()["dl_pattern"]}{getDateToday()}_01.csv",
        "BT":f"{configRead()["bt_pattern"]}{getDateToday()}_01.csv",
        "FT":f"{configRead()["ft_pattern"]}{getDateToday()}_01.csv",
        "IN LINE TEST":f"{configRead()["in_line"]}{getDateToday()}_01.csv"


    }
    return data[stepname]

def get_token(user,pwd):
    url = BASE_URL+"api/user/adsignin"
    r = requests.get(url, auth=(user,pwd),verify=False)
    print(r.status_code)
    if r.status_code != 200:
        return False
    print("CREDENCIAIS VÁLIDAS")
    return {"Cookie":r.text}

def CheckRoute(serial, token,STEPNAME):
    urlRoute = BASE_URL + f"api/Wips/getWipInformationBySerialNumber"
    params = {
        "SiteName":"MANAUS",
        "SerialNumber":serial
    }
    ReqRoute = requests.get(urlRoute,params=params,headers=token,timeout=30,verify=False)
    if ReqRoute.status_code != 200:
        return False
    try:
        global queue
        queue_array_dict = ReqRoute.json()[0]["InQueueRouteSteps"]
        for queue in queue_array_dict:
            if STEPNAME == queue["InQueueRouteStepName"]:
                print("ROTA OK")
                return True
    except Exception:
        return False
        #raise("ERRO: PLACA FORA DE FILA. POR FAVOR VERIFIQUE O HISTÓRICO DA PLACA")
        #return AlertaPulsanteManual(f"ERRO: PLACA FORA DE ROTA!\nA PLACA ESTÁ NA FILA PARA: {queue}")


import os

def arquivo_utilizavel(caminho):
    """
    Retorna True se o arquivo estiver livre para leitura/escrita.
    Retorna False se o Windows informar que ele está sendo usado.
    """
    if not os.path.exists(caminho):
        return False
    
    try:
        # No Windows, renomear para o próprio nome testa o Lock do sistema
        os.rename(caminho, caminho)
        return True
    except PermissionError:
        # O arquivo existe, mas outro processo está segurando ele
        return False
    except Exception:
        # Outros erros (ex: sem permissão de pasta)
        return False

# Exemplo de uso:
arquivo = "dados_vendas.xlsx"

if arquivo_utilizavel(arquivo):
    print("Liberado! Pode abrir e ler os dados.")
    # Coloque seu código de leitura aqui
else:
    print("O arquivo ainda está ocupado por outro programa.")



def getWipId(serial, token):
    urlWipId = BASE_URL + f"api/Wips/getWipIdBySerialNumber"
    params = {
        "SiteName":"MANAUS",
        "SerialNumber":serial
    }
    ReqWipId = requests.get(urlWipId,params=params,headers=token,timeout=30,verify=False)
    if ReqWipId.status_code != 200:
       
        return False
    return ReqWipId.json()[0]["WipId"]

def wipStart(wipId,resource,token,jig=''):
    urlWipStart = BASE_URL + f"api/Wips/{wipId}/start"
    body = {
        "wipId": wipId,
        "resourceName": resource+jig,
        "isSingleWipMode": True
    }
    
    print(body['resourceName'])
    ReqWipStart = requests.post(urlWipStart,json=body,headers=token,verify=False)
    if ReqWipStart.status_code != 200:
        return False
    print(ReqWipStart.status_code)
    return ReqWipStart.json()

def completPass(wipId,token):
    urlWipCompletPass = BASE_URL + f"api/Wips/{wipId}/complete"
    body = {
        "wipId": wipId,
        "isSingleWipMode": True,
    }
    ReqWipComplet = requests.post(urlWipCompletPass,json=body,headers=token,verify=False)
    if ReqWipComplet.status_code != 200:
        return False
    print(ReqWipComplet.status_code)
    return ReqWipComplet.json()

def completFail(wipId,token,reason):
    urlWipCompletFail = BASE_URL + f"api/Wips/{wipId}/complete"
    body = {
        "isSingleWipMode": True,
        "failures": 
        [
            {
                "symptomLabel": f"{reason}",
                "failureMessage": f"{reason}",
                "panelFailureLabelList": 
                [
                    {
                        "wipId": wipId,
                        "failureLabelList":
                        [
                            {
                                "symptomLabel": f"{reason}",
                                "failureMessage": f"{reason}"
                            }
                        ]
                    }
                ]
            }
        ]
}
    ReqWipComplet = requests.post(urlWipCompletFail,json=body,headers=token,verify=False)
    if ReqWipComplet.status_code != 200:
        return False
    print(ReqWipComplet.status_code)
    return ReqWipComplet.json()

def sendPass2Mes(serial, token, resource,STEPNAME,jig=""):
    if CheckRoute(serial, token,STEPNAME):    
        wip = getWipId(serial, token)
        wipStart(wip,resource,token,jig)
        completPass(wip,token)
        return True
    return False

def sendFail2Mes(serial, token, resource,reason,STEPNAME,jig=""):
    if CheckRoute(serial, token,STEPNAME):
        wip = getWipId(serial, token)
        wipStart(wip,resource,token,jig)
        completFail(wip,token,reason)
        return 
    return False

def writeState(date,state,stepname,address,jig):
    with open(address,"w",encoding="utf-8") as iniFile:
        iniFile.write(date+"-"+stepname+"-"+jig+"-"+state)


def readState(address,stepname):
    with open(address,"r",encoding="utf-8") as iniFile:
        content = iniFile.read()
    content = content.split("-")
    if (content[0]==getDateToday()) and (content[1]==stepname):
        return int(content[-1])
    return False


def checkIfIniFileExist(address):
    result = Path(address).exists()
    return result

def extrair_dados(bloco):
    dados = {}
    for chave, padrao in PADROES.items():
        # Usamos re.MULTILINE para lidar com as várias linhas do log
        match = re.search(padrao, bloco, re.MULTILINE)
        if match:
            dados[chave] = match.group(1).strip()
        else:
            # Se não achar, coloca vazio ou N/A para não dar erro depois
            dados[chave] = "" 
    return dados

if __name__ =="__main__":
    content = configRead()
    print(content)
    DL_PATTERN = content["dl_pattern"]
    BT_PATTERN = content["bt_pattern"]
    STEPNAME = content["stepname"]
    FT_PATTERN = content["ft_pattern"]
    STATE_FILE = content["state_file"]
    USERNAME = content["username"]
    PASSWORD = content["password"]
    print(STATE_FILE)
    token = get_token(USERNAME,PASSWORD)
    CheckRoute(serial="R5717439720L1",token=token,STEPNAME=STEPNAME)
    current_day = getDateToday()

    print(fileName(content["stepname"]))