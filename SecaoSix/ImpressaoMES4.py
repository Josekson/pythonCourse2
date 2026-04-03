import requests
import urllib3
from getpass import getpass
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
login = input("Digite seu ID:")
pwd = getpass("Digite sua senha:")
#auth=("SVCMAN_TESTSAM","kBSlykcsj75)!QL95R\\]r'{,i") PARA ADSIGNIN
BASE_URL = "https://man-prd.jemsms.corp.jabil.org/api-external-api/" 

def get_token():
    url = BASE_URL+"api/user/signin"
    r = requests.get(url, auth=(login,pwd),verify=False)
    if r.status_code != 200:
        raise Exception("CREDENCIAIS INCORRETAS")
    print("CREDENCIAIS VÁLIDAS")
    return {"Cookie":r.text}

def WipGenerate(token):
    generate_wip_url = BASE_URL + "api/plannedorder/generateplannedorderwip"

    planOrder = input("Digite o plano de ordem: ")
    planOrder = planOrder.strip()
    qty = input("Digite a quantidade de placas que deseja imprimir: ")
    qty = qty.strip()
    isNum = qty.isnumeric()
    if not isNum:
        raise Exception("Digite um número válido")
    body = {
    "orderNumber": planOrder,
    "quantity": qty,
    "allowMultipleSerialNumbers": True
    }
    r1 = requests.post(generate_wip_url, json=body, headers=token,timeout=30,verify=False)
    if r1.status_code != 200:
        raise Exception("Plano de ordem incorreto!")
    return r1.json()

header = get_token()
resposta = WipGenerate(header)

serialArray = resposta["Data"]["GeneratedWipList"]
print(serialArray)
lenserialArray = len(serialArray)
print(lenserialArray)