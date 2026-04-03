from pathlib import Path

from selenium import webdriver #importar options

from selenium.webdriver.chrome.service import Service

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from bs4 import BeautifulSoup

from time import sleep

from dotenv import load_dotenv
import os

load_dotenv()

user = os.getenv('login')
pwd = os.getenv('senha')
codigo = '84733049'

TIME_2_WAIT = 10

ROOT_FOLDER = Path(__file__).parent
CHROME_DRIVER = ROOT_FOLDER / 'drivers' / 'chromedriver.exe'

chrome_options = webdriver.ChromeOptions()
#chrome_options.add_argument('--headless')
chrome_service = Service(executable_path=CHROME_DRIVER)

chrome_browser = webdriver.Chrome(
    options=chrome_options,
    service=chrome_service,
)

chrome_browser.get(
    'https://tecwinweb.aduaneiras.com.br/Modulos/Usuario/Login.aspx?ReturnUrl=%2fModulos%2fCodigoNcm%2fCodigoNcm.aspx%3fcodigoNcm%3d85423939&codigoNcm=85423939'
    )

login = WebDriverWait(chrome_browser,TIME_2_WAIT).until(
    EC.presence_of_element_located(
        (By.ID,'txtEmail')
    )
)

login.send_keys(user)
#login.send_keys(Keys.TAB)

senha = chrome_browser.find_element(By.ID,'txtSenha')
senha.send_keys(pwd)
senha.send_keys(Keys.ENTER)

NCMcode = WebDriverWait(chrome_browser,TIME_2_WAIT).until(
    EC.presence_of_element_located(
        (By.ID,'txtCodigoNcm')
    )
)

NCMcode.send_keys(codigo)
NCMcode.send_keys(Keys.ENTER)

columm1 = WebDriverWait(chrome_browser,TIME_2_WAIT).until(
    EC.presence_of_element_located(
        (By.ID,f'lItemDescricao{codigo}001')
    )
)

html_da_pagina = chrome_browser.page_source

parsed_html = BeautifulSoup(html_da_pagina,'html.parser')

codeGot = parsed_html.select_one(f'#lItem{codigo}001 > td.tabela-coluna2 > div')
if codeGot is not None:
    finalCode = codeGot.text
    print(finalCode)
