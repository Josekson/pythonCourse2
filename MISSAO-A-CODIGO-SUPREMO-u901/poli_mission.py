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
sheet.title = "plan_u901"

# Definindo cabeçalho
sheet.cell(1,1,'horario_spi_bot')
sheet.cell(1,2,'horario_spi_top')
sheet.cell(1,3,'horario_aoi_top')
sheet.cell(1,4,'inventoryID_1601')
sheet.cell(1,5,'linha_top')
sheet.cell(1,6,'assembled_date')
sheet.cell(1,7,'serial')

dados = []

for serial in seriais:
    spi_bot = False
    spi_top = False
    aoi_top = False 
    nxt_bot = False
    pcbFound = False
    serial = serial.strip()
    wip_id = getWipId(serial, token)
    if wip_id is False:
        print('ERRO!!!!')
        sheet.append([serial,
                      'SERIAL NAO CONSTA NO MES',
                      'SERIAL NAO CONSTA NO MES',
                      'SERIAL NAO CONSTA NO MES',
                      'SERIAL NAO CONSTA NO MES',
                      'SERIAL NAO CONSTA NO MES'])
        continue
    else:
        #History
        result = getHistory(wip_id,token)
        processos = result['Wips'][0]['OperationHistories']

        for processo in processos:
            if spi_top and spi_bot and aoi_top and nxt_bot:
                break
            #status = processo['OperationStatus']
            if processo['RouteStepName'] == 'SPI BOT':
                data_spi_bot = processo['ArrivalDateTime']  # pode vir com .fração e/ou timezone (ex: -04:00, +00:00)

# Você quer só até "YYYY-MM-DDTHH:MM:SS" (19 caracteres)
                data_spi_bot_base = data_spi_bot[:19]  # "2025-09-08T23:00:00"

                # Converte para datetime (sem fração e sem timezone)
                parsed_date_spi_bot = datetime.strptime(data_spi_bot_base, "%Y-%m-%dT%H:%M:%S")
                parsed_date_spi_bot = parsed_date_spi_bot.strftime("%m/%d/%Y %H:%M:%S")
                                
                spi_bot = True
                #linha = processo['ManufacturingArea']
                continue

            if processo['RouteStepName'] == 'SPI TOP':
                data_spi_top = processo['ArrivalDateTime']  # pode vir com fração e/ou timezone

                # Você quer só até "YYYY-MM-DDTHH:MM:SS"
                data_spi_top_base = data_spi_top[:19]  # "2025-09-08T23:00:00"

                # Converte para datetime (sem fração e sem timezone)
                parsed_date_spi_top = datetime.strptime(data_spi_top_base, "%Y-%m-%dT%H:%M:%S")
                parsed_date_spi_top = parsed_date_spi_top.strftime("%m/%d/%Y %H:%M:%S")
                #linha = processo['ManufacturingArea']
                spi_top = True
                continue

            if processo['RouteStepName'] == 'AOI-POS-TOP':
                data_aoi_top = processo['ArrivalDateTime']  # pode vir com fração e/ou timezone

                # Você quer só até "YYYY-MM-DDTHH:MM:SS"
                data_aoi_top_base = data_aoi_top[:19]  # "2025-09-08T23:00:00"

                # Converte para datetime (sem fração e sem timezone)
                parsed_date_aoi_top = datetime.strptime(data_aoi_top_base, "%Y-%m-%dT%H:%M:%S")
                parsed_date_aoi_top = parsed_date_aoi_top.strftime("%m/%d/%Y %H:%M:%S")
                #linha = processo['ManufacturingArea']
                aoi_top = True
                continue

            if processo['RouteStepName'] == 'NXT BOT':

                data_nxt_bot = processo['ArrivalDateTime']  # pode vir com fração e/ou timezone

                # Você quer só até "YYYY-MM-DDTHH:MM:SS"
                data_nxt_bot_base = data_nxt_bot[:19]  # "2025-09-08T23:00:00"

                # Converte para datetime (sem fração e sem timezone)
                parsed_date_nxt_bot = datetime.strptime(data_nxt_bot_base, "%Y-%m-%dT%H:%M:%S")
                parsed_date_nxt_bot = parsed_date_nxt_bot.strftime("%m/%d/%Y %H:%M:%S")


                linha_nxt_bot = processo['ManufacturingArea']
                #linha = processo['ManufacturingArea']
                nxt_bot = True
                continue


        
        #Geneology
        result2 = getGen(wip_id,token)
        gen = result2['WipGenealogy']
        for material in gen:
            if material['CRD'] == 'U901':
# (assumindo que você tem a string original completa aqui)
                data_crd = processo['ArrivalDateTime']  # pode vir com fração e/ou timezone

                # Você quer só até "YYYY-MM-DDTHH:MM:SS"
                data_crd_base = data_crd[:19]  # "2025-09-08T23:00:00"

                # Converte para datetime (sem fração e sem timezone)
                parsed_date_crd = datetime.strptime(data_crd_base, "%Y-%m-%dT%H:%M:%S")
                parsed_date_crd = parsed_date_crd.strftime("%m/%d/%Y %H:%M:%S")

                iventoryId = material['InventoryID']
                break







        sheet.append([parsed_date_spi_bot,parsed_date_spi_top,parsed_date_aoi_top,iventoryId,linha_nxt_bot,parsed_date_crd,serial])
        print(serial,parsed_date_spi_bot,parsed_date_spi_top,parsed_date_aoi_top,iventoryId,parsed_date_crd,linha_nxt_bot)

actual_date = datetime.now().timestamp()
name_file = f'serials_{actual_date}.xlsx'         
file = Path.joinpath(caminho_original,name_file)
wb.save(file)
