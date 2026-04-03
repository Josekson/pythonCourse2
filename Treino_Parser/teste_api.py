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
    

def get_token(user,pwd):
    url = BASE_URL+"api/user/adsignin"
    r = requests.get(url, auth=(user,pwd),verify=False)
    if r.status_code != 200:
        return False
    print("CREDENCIAIS VÁLIDAS")
    return {"Authorization":"Bearer "+r.text}



def CheckRoute(serial, token,STEPNAME):
    urlRoute = BASE_URL + f"api/Wips/getWipInformationBySerialNumber"
    params = {
        "SiteName":"MANAUS",
        "SerialNumber":serial
    }
    ReqRoute = requests.get(urlRoute,params=params,headers=token,timeout=30,verify=False)
    print(ReqRoute.status_code)
    if ReqRoute.status_code != 200:
        return False
    try:
        global queue
        queue_array_dict = ReqRoute.json()[0]["InQueueRouteSteps"]
        
        for queue in queue_array_dict:
            print(queue)
            if STEPNAME == queue["InQueueRouteStepName"]:
                print("ROTA OK")
                return True
    except Exception:
        return False
    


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
    CheckRoute(serial="R5528688886B1",token=token,STEPNAME=STEPNAME)