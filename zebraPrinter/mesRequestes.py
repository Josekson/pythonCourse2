from pathlib import Path
import os
import requests
import urllib3
from dotenv import load_dotenv
from openpyxl import Workbook
from openpyxl.worksheet.worksheet import Worksheet
from datetime import datetime
from pathlib import Path

load_dotenv()
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


USER = os.getenv('User').strip()
PWD = os.getenv('Password').strip()
BASE_URL = os.getenv('BaseURL').strip()
RESOURCE = os.getenv("ResourceName").strip()
STEPNAME = os.getenv("StepName").strip()
DIR = os.getenv('Dir').strip()
DIR = Path(DIR)
print(DIR)
TOKEN = None
assemblyNo = None
lista = []

def get_token(user: str, pwd: str, baseURL: str):
    global TOKEN
    url = baseURL + "api/user/adsignin"
    r = requests.get(url, auth=(user, pwd), verify=False, timeout=10)
    if r.status_code != 200:
        print('FALHA AO CONECTAR JEMSTS. TENTANDO NOVAMENTE EM 30 segundos...')
        return False
    TOKEN = {"Cookie": r.text}


def sendEcn(pallet,ecn):
    urlEcn = 'http://brmanm0app41/RpaSamsungApi/api/ECN'
    body = {
        "samPallet":pallet,
        "ecnCode":ecn
    }
    
    reqEcn = requests.post(urlEcn,json=body,timeout=30,verify=False)
    print(reqEcn.status_code)
    print(reqEcn.json())


def containerInformations(container, token):

    urlContainer = BASE_URL + f"api/containers/containerhierarchy/contents/external"
    params = {
        "SiteCode":"MAN",
        "Container":container,
    }
    reqContainer = requests.get(urlContainer,params=params,headers=token,timeout=30,verify=False)
    if reqContainer.status_code != 200:
        return False
    return reqContainer.json()


def extractContainerInformations(response):
    global assemblyNo, lista,assemblyNo,boxCount,capacity
    lista = []
    qtyContainer = response["ChildContainers"]
    for valor in qtyContainer:
        serialList = valor["ContainerDetails"]["WIPSerialNumbers"]
        
        for serial in serialList:
            serial = serial["SerialNumber"]
            lista.append(serial)
    print(lista)
    firstSerial = lista[0] 
    print("firstSerial: ",firstSerial)
    assemblyNo = response["ChildContainers"][0]["ContainerDetails"]["AssemblyNumber"] 
    print("assemblyNo:",assemblyNo)
    boxCount = response["ChildContainersCount"] 
    print("boxCount: ",boxCount)
    capacity = response["OverpackCapacities"][0]["MaxQuantity"]
    print("capacity: ",capacity)


def wipFamily(assembly, token):
    global family
    urlFamily = BASE_URL + f"api/assembly/assemblybyname"
    params = {
        "SiteName":"MANAUS",
        "CustomerName":"SAMSUNG",
        "AssemblyName":assembly,
    }
    reqFamily = requests.get(urlFamily,params=params,headers=token,timeout=30,verify=False)
    if reqFamily.status_code != 200:
        return False
    response = reqFamily.json()
    #print(response)
    family = response["AssemblyInformation"][0]["ProductFamilyName"]
    print("Family: ",family)


def createSheet(ecn,pallet,lista:list):

    header = ['ecn','pallet','serial']

    wb = Workbook()
    sheet:Worksheet = wb.active
    sheet.title = "plan1"

    sheet.append(header)

    for serial in lista:
        sheet.append([ecn,pallet,serial])

    actual_date = datetime.now().timestamp()
    name_file = f'{ecn}_{actual_date}.xlsx'         
    file = Path.joinpath(DIR,name_file)
    print(file)
    wb.save(file)


def gerar_arquivo_impressao(
                            label='Samsung Pallet Large ECN 300.lwl',
                            printerNumber=48,
                            pallet="",
                            family="",
                            ecn="",
                            assembly="",
                            boxCount="",
                            capacity="",
                            quantity=1,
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
   


def main(pallet,ecn):
    try:
        print("Aguardando primeira autenticação...")
        get_token(user=USER,pwd=PWD,baseURL=BASE_URL)
        print('CONECTADO AO JEMSTS COM SUCESSO!')
        print('BUSCANDO INFORMAÇÕES DO CONTAINER!')
        response = containerInformations(pallet, token=TOKEN)
        extractContainerInformations(response)
        wipFamily(assembly=assemblyNo, token=TOKEN)
        createSheet(ecn,pallet,lista)
        gerar_arquivo_impressao(
                                    pallet=pallet,
                                    family=family,
                                    ecn=ecn,
                                    assembly=assemblyNo,
                                    boxCount=boxCount,
                                    capacity=capacity
                                    )
        sendEcn(pallet,ecn)

        return True
    except Exception as e:
        print("erro: ",e)
        return False

print("mesquest aq")
if __name__=="__main__":
    ...
    #sendEcn("josekonpallet",'joseksonEcn')