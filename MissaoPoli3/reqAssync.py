from dotenv import load_dotenv
import os
import requests
import urllib3
from datetime import datetime
from pathlib import Path
import sys
from openpyxl import Workbook
from openpyxl.worksheet.worksheet import Worksheet

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


if getattr(sys, 'frozen', False):
    # Se estiver rodando como um executável (PyInstaller)
    caminho_original = Path(sys.executable).parent
else:
    # Se estiver rodando como script .py normal
    caminho_original = Path(__file__).parent

caminho_txt = caminho_original / 'seriais.txt'

print('Created by: Josekson Gonçalves da Silva\n')

load_dotenv()

header_poli = ['data','serial','linha','processo']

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


def getHistoryByWipId(wipId, token):
    urlHistory = BASE_URL + f"api/Wips/{wipId}/OperationHistories"
    ReqHistory = requests.get(urlHistory,headers=token,timeout=30,verify=False)
    if ReqHistory.status_code != 200:
        return False
    return ReqHistory.json()


def getGen(wipId, token):
    urlHistory = BASE_URL + f"api/Wips/{wipId}/genealogy"
    ReqHistory = requests.get(urlHistory,headers=token,timeout=30,verify=False)
    if ReqHistory.status_code != 200:
        return False
    return ReqHistory.json()


def getHistoryBySerialNumber(serial:str, token):
    urlHistory = BASE_URL + "api/Wips/OperationHistories"
    params = {
        'SiteName':'MANAUS',
        'CustomerName':'SAMSUNG',
        'SerialNumber':serial
    }

    ReqHistory = requests.get(urlHistory,params=params,headers=token,timeout=30,verify=False)
    if ReqHistory.status_code != 200:
        return False
    return ReqHistory.json()

with open(caminho_txt,'r',encoding='utf-8') as f:
    seriais = f.read().split('\n')

# header_poli = ['data','serial','linha','processo']

token = get_token(user,pwd)

wb = Workbook()
sheet:Worksheet = wb.active
sheet.title = "plan1"

# Definindo cabeçalho
sheet.cell(1,1,'WipID')
sheet.cell(1,2,'serial')
sheet.cell(1,3,'lastScanned')
sheet.cell(1,4,'datalastScanned')

dados = []

for serial in seriais:
    pcbFound = False
    serial = serial.strip()
    resposta_suprema = getHistoryBySerialNumber(serial,token)
    #print(resposta_suprema)
   
    if resposta_suprema is False:
        print('ERRO!!!!')
        continue
    else:
        wipId = resposta_suprema['Wips'][0]['WipId']
        #print(wipId)
        lastScanned = resposta_suprema['Wips'][0]['OperationHistories'][0]['RouteStepName']
        #print(lastScanned)
        data_lastScanned = resposta_suprema['Wips'][0]['OperationHistories'][0]['ArrivalDateTime']
        data_lastScanned_base = data_lastScanned[:19]
        parsed_date_lastScanned = datetime.strptime(data_lastScanned_base, "%Y-%m-%dT%H:%M:%S")
        parsed_date_lastScanned = parsed_date_lastScanned.strftime("%m/%d/%Y %H:%M:%S")
        #print(parsed_date_lastScanned)
        

        sheet.append([wipId,serial,lastScanned,parsed_date_lastScanned])
        print(wipId,serial,lastScanned,parsed_date_lastScanned)
        
actual_date = datetime.now().timestamp()
name_file = f'serials_{actual_date}.xlsx'         
file = Path.joinpath(caminho_original,name_file)
wb.save(file)
