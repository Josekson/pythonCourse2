from time import sleep
from pathlib import Path
import os
import requests
from threading import Thread
import urllib3
from dotenv import load_dotenv
import subprocess
import pyautogui
pyautogui.FAILSAFE = False

# ✅ PySide6
from PySide6.QtWidgets import QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PySide6.QtCore import Qt
from PySide6.QtCore import Qt, QTimer


#WATCH_DIR = Path(__file__).parent / "Testando"
POLL_SECONDS = 0.5


load_dotenv()
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


USER = os.getenv('User').strip()
PWD = os.getenv('Password').strip()
JABIL_EYE_URL = os.getenv('jabileyeUrl').strip()
BASE_URL = os.getenv('BaseURL').strip()
WATCH_DIR_ = os.getenv('WatchDir').strip()
WATCH_DIR = Path(WATCH_DIR_)
RESOURCE = os.getenv("ResourceName").strip()
STEPNAME = os.getenv("StepName").strip()
LARGURA, ALTURA = pyautogui.size()
TOKEN = None


def get_token(user: str, pwd: str, baseURL: str):
    global TOKEN
    url = baseURL + "api/user/adsignin"
    while True:
        r = requests.get(url, auth=(user, pwd), verify=False, timeout=10)
        if r.status_code != 200:
            print('FALHA AO CONECTAR JEMSTS. TENTANDO NOVAMENTE EM 30 segundos...')
            sleep(30)
            continue
        TOKEN = {"Cookie": r.text}
        sleep(21600)


t1 = Thread(target=get_token, args=(USER, PWD, BASE_URL), daemon=True)
t1.start()

print("Aguardando primeira autenticação...")
while TOKEN is None:
    sleep(0.5)
print('CONECTADO AO JEMSTS COM SUCESSO!')



def getWipId(serial, token):
    urlWipId = BASE_URL + f"api/Wips/getWipIdBySerialNumber"
    params = {
        "SiteName":"MANAUS",
        "SerialNumber":serial
    }
    ReqWipId = requests.get(urlWipId,params=params,headers=token,timeout=30,verify=False)
    if ReqWipId.status_code != 200:
        return False
    print(ReqWipId.json()[0]["WipId"])
    return ReqWipId.json()[0]["WipId"]



def ListDefectsByWipId(wipId, token):
    urlListDefects = BASE_URL + f"api/Wips/ListDefectsByWipId"
    params = {
        "WipId":wipId,
        "OnlyOpenDefects": True
    }

    ReqListDefects = requests.get(urlListDefects,params=params,headers=token,timeout=30,verify=False)
    if ReqListDefects.status_code != 200:
        return False
    return ReqListDefects.json()

    
def wipStart(wipId,resource,token,jig=''):
    urlWipStart = BASE_URL + f"api/Wips/{wipId}/start"
    body = {
        "wipId": wipId,
        "resourceName": resource+jig,
        "isSingleWipMode": True
    }
    print(body)
    print(body['resourceName'])
    ReqWipStart = requests.post(urlWipStart,json=body,headers=token,verify=False)
    print(ReqWipStart.status_code)
    if ReqWipStart.status_code != 200:
        return False
    
    return ReqWipStart.json()



def addrework(wipId, token,defectId):
    urlAddrework = BASE_URL + f"api/inspectionandrework/{wipId}/addrework"
    body = {
        "WipId":wipId,
        "reworkCategory": "Rework",
        "indictmentId":defectId
    }
    Reqaddrework = requests.post(urlAddrework,json=body,headers=token,timeout=30,verify=False)
    if Reqaddrework.status_code != 200:
        return False
    return Reqaddrework.json()


def completPass(wipId,token):
    urlWipCompletPass = BASE_URL + f"api/Wips/{wipId}/complete"
    body = {
        "wipId": wipId,
        "isSingleWipMode": True,
    }

    ReqWipComplet = requests.post(urlWipCompletPass,json=body,headers=token,verify=False)
    if ReqWipComplet.status_code != 200:
        return False
    print(ReqWipComplet.status_code,'oi')
    return ReqWipComplet.json()


wip_id = getWipId("TESTEAPI12345", TOKEN)



listDefects = ListDefectsByWipId(wip_id,TOKEN)
#print(listDefects)

if len(listDefects)>0:
    for i in listDefects:
        print(i)
        wipStart(wip_id,RESOURCE,TOKEN)
        defectId=i['IndictmentId']
        #print(defectId)
        addrework(wip_id,TOKEN,defectId)
        
wipStart(wip_id,RESOURCE,TOKEN)
completPass(wip_id,TOKEN)