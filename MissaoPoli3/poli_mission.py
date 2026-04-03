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


spi_bot = False
spi_bot = False
aoi_top = False 
nxt_bot = False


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
sheet.cell(1,1,'WipID')
sheet.cell(1,2,'serial')
sheet.cell(1,3,'lastStatus')

dados = []

for serial in seriais:
    pcbFound = False
    serial = serial.strip()
    wip_id = getWipId(serial, token)
    if wip_id is False:
        print('ERRO!!!!')
        continue
    else:
        #History
        result = getHistory(wip_id,token)
        processos = result['Wips'][0]['OperationHistories']

        for processo in processos:
            #status = processo['OperationStatus']
            if processo['RouteStepName'] == 'SPI TOP':
                data_spi_bot = processo['ArrivalDateTime']
                containerDate_spi_bot = data_spi_bot.split('T')[0]
                date_spi_bot = datetime.strptime(containerDate_spi_bot,'%Y-%m-%d')
                parsed_date_spi_bot = date_spi_bot.strftime('%d/%m/%Y')
                spi_bot = True
                #linha = processo['ManufacturingArea']
                continue

            if processo['RouteStepName'] == 'SPI TOP':
                data_spi_top = processo['ArrivalDateTime']

                dt_raw = processo['StartDateTime'][:19]
                dt_obj = datetime.strptime(dt_raw, "%Y-%m-%dT%H:%M:%S")
                dt_obj = dt_obj.strftime("%m/%d/%Y %H:%M:%S")

                spi_top = True
                continue

            if processo['RouteStepName'] == 'AOI-POS-TOP':
                data_aoi_top = processo['ArrivalDateTime']
                containerDate_aoi_top = data_aoi_top.split('T')[0]
                date_aoi_top = datetime.strptime(containerDate_aoi_top,'%Y-%m-%d')
                parsed_date_aoi_top = date_aoi_top.strftime('%d/%m/%Y')
                #linha = processo['ManufacturingArea']
                aoi_top = True
                continue

            if processo['RouteStepName'] == 'NXT BOT':

                data_nxt_bot = processo['ArrivalDateTime']
                containerDate_nxt_bot = data_nxt_bot.split('T')[0]
                date_nxt_bot = datetime.strptime(containerDate_nxt_bot,'%Y-%m-%d')
                parsed_date_nxt_bot = date_nxt_bot.strftime('%d/%m/%Y')
                linha_nxt_bot = processo['ManufacturingArea']
                #linha = processo['ManufacturingArea']
                nxt_bot = True
                continue

            if spi_bot and spi_bot and aoi_top and nxt_bot:
                break
        
        #Geneology
        result2 = getGen(wip_id,token)
        gen = result2['WipGenealogy']
        for material in gen:
            if material['CRD'] == 'U901':
                data_crd = processo['ArrivalDateTime']
                containerDate_crd = data_crd.split('T')[0]
                date_crd = datetime.strptime(containerDate_crd,'%Y-%m-%d')
                parsed_date_crd = date_crd.strftime('%d/%m/%Y')
                iventoryId = material['InventoryID']
                break


        sheet.append([parsed_date_spi_bot,dt_obj,parsed_date_aoi_top,iventoryId,parsed_date_crd,linha_nxt_bot])
        print(parsed_date_spi_bot,dt_obj,parsed_date_aoi_top,iventoryId,parsed_date_crd,linha_nxt_bot)

actual_date = datetime.now().timestamp()
name_file = f'serials_{actual_date}.xlsx'         
file = Path.joinpath(caminho_original,name_file)
wb.save(file)
