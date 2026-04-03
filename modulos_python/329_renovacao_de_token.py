import requests
from time import sleep
from threading import Thread
import urllib3
from dotenv import load_dotenv
import os   

load_dotenv()

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

user = os.getenv('User') 
pwd = os.getenv('Password') 
BASE_URL = os.getenv('BaseURL')
token = None

def get_token(user:str,pwd:str,baseURL):
    global token
    url = baseURL+"api/user/adsignin"
    while True:
        r = requests.get(url, auth=(user,pwd),verify=False,timeout=10)
        if r.status_code != 200:
            print('FALHA AO CONECTAR JEMSTS. TENTANDO NOVAMENTE EM 30 segundos...')
            sleep(30)
            continue
        token = {"Cookie":r.text}
        sleep(21600)

t1 = Thread(target=get_token,args=(user,pwd,BASE_URL),daemon=True)
t1.start()

print("Aguardando primeira autenticação...")
while token is None:
    sleep(0.5)
print('CONECTADO AO JEMSTS COM SUCESSO!')
