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


spi_top = False
spi_bot = False
pcb = False 
pcbStr = "False"
parsed_date_pcb = 'None'

if getattr(sys, 'frozen', False):
    # Se estiver rodando como um executável (PyInstaller)
    caminho_original = Path(sys.executable).parent
else:
    # Se estiver rodando como script .py normal
    caminho_original = Path(__file__).parent

caminho_txt = caminho_original / 'seriais.txt'

print('Created by: Josekson Gonçalves da Silva\n')

load_dotenv()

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


def getHistory(wipId, token):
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


with open(caminho_txt,'r',encoding='utf-8') as f:
    seriais = f.read().split('\n')

# header_poli = ['data','serial','linha','processo']

token = get_token(user,pwd)

wb = Workbook()
sheet:Worksheet = wb.active
sheet.title = "plan1"

# Definindo cabeçalho
sheet.cell(1,1,'serial')
sheet.cell(1,2,'status_spi_bot')
sheet.cell(1,3,'status_spi_top')
sheet.cell(1,4,'lavagem?')
sheet.cell(1,5,'data')


for serial in seriais:

    serial = serial.strip()
    wip_id = getWipId(serial, token)
    if wip_id is False:
        print('ERRO!!!!')
        sheet.append([serial,'SERIAL NAO CONSTA NO MES','SERIAL NAO CONSTA NO MES','SERIAL NAO CONSTA NO MES','SERIAL NAO CONSTA NO MES'])
        continue
    else:
        #History
        result = getHistory(wip_id,token)
        processos = result['Wips'][0]['OperationHistories']

        for processo in processos:
            if spi_top and spi_bot and pcb:
                break
            #status = processo['OperationStatus']
            if processo['RouteStepName'] == 'SPI BOT':
                status_spi_bot = processo['OperationStatus']
                data_spi_bot = processo['ArrivalDateTime']
                containerDate_spi_bot = data_spi_bot.split('T')[0]
                date_spi_bot = datetime.strptime(containerDate_spi_bot,'%Y-%m-%d')
                parsed_date_spi_bot = date_spi_bot.strftime('%d/%m/%Y')
                spi_bot = True
                #linha = processo['ManufacturingArea']
                continue

            if processo['RouteStepName'] == 'SPI TOP':
                status_spi_top = processo['OperationStatus']
                data_spi_top = processo['ArrivalDateTime']
                containerDate_spi_top = data_spi_top.split('T')[0]
                date_spi_top = datetime.strptime(containerDate_spi_top,'%Y-%m-%d')
                parsed_date_spi_top = date_spi_top.strftime('%d/%m/%Y')
                #linha = processo['ManufacturingArea']
                spi_top = True
                continue
                
                #LAVAGEM
            if processo['ManufacturingArea'] == 'PCB CLEANING':
                data_pcb = processo['ArrivalDateTime']
                containerDate_pcb,horario_pcb = data_pcb.split('T')

                horario_pcb = horario_pcb.split('.')[0]
                horario_pcb = str(horario_pcb)


                date_pcb = datetime.strptime(containerDate_pcb,'%Y-%m-%d')
                parsed_date_pcb = date_pcb.strftime('%d/%m/%Y')

                parsed_date_pcb = str(parsed_date_pcb)
                parsed_date_pcb = parsed_date_pcb + '-'+horario_pcb


                #linha = processo['ManufacturingArea']
                pcb = True
                pcbStr = str(pcb)
                continue

    
        sheet.append([serial,status_spi_bot,status_spi_top,pcbStr,parsed_date_pcb])
        print(serial,status_spi_bot,status_spi_top,pcbStr,parsed_date_pcb)

actual_date = datetime.now().timestamp()
name_file = f'serials_{actual_date}.xlsx'         
file = Path.joinpath(caminho_original,name_file)
wb.save(file)
