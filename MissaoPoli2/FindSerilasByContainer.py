from dotenv import load_dotenv
import os
import requests
import urllib3
from datetime import datetime
from pathlib import Path
import sys
from openpyxl import Workbook

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

if getattr(sys, 'frozen', False):
    # Se estiver rodando como um executável (PyInstaller)
    caminho_original = Path(sys.executable).parent
else:
    # Se estiver rodando como script .py normal
    caminho_original = Path(__file__).parent

print('Created by: Josekson Gonçalves da Silva\n')

load_dotenv()

header_pallet = ['Data','Sampallet','Nr BOX','Serial','Fert']
header_box = ['Data','Nr BOX','Serial']


BASE_URL = os.getenv('URL')
user = os.getenv('User')
pwd = os.getenv('Password')

def get_token(user,pwd):
    url = BASE_URL+"api/user/adsignin"
    r = requests.get(url, auth=(user,pwd),verify=False)
    if r.status_code != 200:
        return False
    print("CREDENCIAIS VÁLIDAS")
    print('CONECTADO AO MES 4.0')
    return {"Cookie":r.text}

def getSerialsByContainer(container, token):
    urlWipId = BASE_URL + f"api/containers/containerhierarchy/contents/external"
    params = {
        "SiteCode":"MAN",
        "Container":container
    }
    ReqWipId = requests.get(urlWipId,params=params,headers=token,timeout=30,verify=False)
    if ReqWipId.status_code != 200:
        return False
    return ReqWipId.json()

def SerialsByPallets(parsed_date,containers,containerName,token):
    wb = Workbook()
    sheet = wb.active
    sheet.title = "plan1"
    sheet.append(header_pallet)

    for i in containers:
        boxName = i['ContainerNumber']
        qty = i['ContainerDetails']['ContainerTotalItems']
        serials = i['ContainerDetails']['WIPSerialNumbers']
        for j in serials:
            serial = j['SerialNumber']
            wipId = getWipId(serial,token)
            fert = getWipInfo(wipId,token)
            print(f'Serial: {serial} - Fert: {fert}')
            sheet.append([parsed_date,containerName,boxName,serial,fert])
        sheet.append(['Qtd',qty])
    file = Path.joinpath(caminho_original,f'serials_by_{pallet}.xlsx')
    wb.save(file)
    
    print('OPERAÇÃO REALIZADA COM SUCESSO!')



def getWipId(serial, token):
    urlWipId = BASE_URL + f"api/Wips/getWipIdBySerialNumber"
    params = {
        "SiteName":"MANAUS",
        "SerialNumber":serial
    }
    ReqWipId = requests.get(urlWipId,params=params,headers=token,timeout=30,verify=False)
    if ReqWipId.status_code != 200:
        raise Exception('OCORREU ERRO EM OBTER WIP')
    return ReqWipId.json()[0]["WipId"]


def getWipInfo(wipId,token):
    ...
    urlWipId = BASE_URL + f"api/Wips/{wipId}"
    r = requests.get(urlWipId,headers=token,verify=False,timeout=30)
    if r.status_code != 200:
        raise Exception('OCORREU ERRO EM OBTER WIP')
    return r.json()['MaterialName']


def serialsByBoxes(parsed_date,qtySerials,serials,containerName):
    wb = Workbook()
    sheet = wb.active
    sheet.title = "plan1"
    sheet.append(header_box)
    for serial in serials:
        serial = serial['SerialNumber']
        sheet.append([parsed_date,containerName,serial])
    sheet.append(['Qtd',qtySerials])
    file = Path.joinpath(caminho_original,f'serials_by_{pallet}.xlsx')
    wb.save(file)
    print('OPERAÇÃO REALIZADA COM SUCESSO!')



token = get_token(user,pwd)
while True:
    while True:
        pallet = input('Digite o palete aqui: ')
        result = getSerialsByContainer(pallet,token)
        if result is not False:
            break
        else:
            print('ERRO AO OBTER SERIAL, VERIFIQUE O CÓDIGO DO PALETE E TENTE NOVAMENTE!')

    print('Requisição realizada com sucesso... Realizando tratamento de dados.')

    print(f'Status do container: {result['ContainerStatus']}')
    if result['ContainerStatus'] == 'Scrapped':
        print(f'O {pallet} ESTÁ COM STATUS DE SCRAPPED. DESSA FORMA NÃO É POSSÍVEL OBTER SEUS SERIAIS!')
        continue

    containerName = result['ContainerNumber']
    containerType = result['ContainerUsageType']

    if containerType == 'Box':
        containerDetails = result['ContainerDetails']
        containerDate = containerDetails['ContainerPackedDate']
        containerDate = containerDate.split('T')[0]
        date = datetime.strptime(containerDate,'%Y-%m-%d')
        parsed_date = date.strftime('%d/%m/%Y')
        qtySerials = containerDetails['ContainerTotalItems']
        serials = containerDetails['WIPSerialNumbers']
        serialsByBoxes(parsed_date,qtySerials,serials,containerName)

    else:
        containerDate = result['ContainerCloseDate']
        containerDate = containerDate.split('T')[0]

        date = datetime.strptime(containerDate,'%Y-%m-%d')
        parsed_date = date.strftime('%d/%m/%Y')

        boxesQty = result['ChildContainersCount']
        containers = result['ChildContainers']
        SerialsByPallets(parsed_date,containers,containerName,token)