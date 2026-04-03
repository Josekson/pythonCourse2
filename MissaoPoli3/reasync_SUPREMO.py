import asyncio
import aiohttp
import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from openpyxl import Workbook
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
load_dotenv()

BASE_URL = os.getenv('URL')
USER = os.getenv('User')
PWD = os.getenv('Password')

# Recomendação: 50 é o equilíbrio ideal entre velocidade e estabilidade para o MES
CONCURRENCY_LIMIT = 50 
progress_counter = 0

def get_token():
    url = f"{BASE_URL}api/user/adsignin"
    try:
        r = requests.get(url, auth=(USER, PWD), verify=False, timeout=15)
        if r.status_code == 200:
            print("✅ LOGIN REALIZADO COM SUCESSO")
            return {"Cookie": r.text}
    except Exception as e:
        print(f"❌ Erro no Login: {e}")
    return None

async def fetch_history(session, serial, token, semaphore, total_seriais):
    global progress_counter
    url = f"{BASE_URL}api/Wips/OperationHistories"
    serial = serial.strip()
    params = {'SiteName': 'MANAUS', 'CustomerName': 'SAMSUNG', 'SerialNumber': serial}
    
    max_retries = 3
    
    async with semaphore:
        for attempt in range(max_retries):
            try:
                # Timeout de 60s para evitar o erro que você teve
                async with session.get(url, params=params, headers=token, ssl=False, timeout=60) as response:
                    
                    if response.status != 200:
                        if attempt < max_retries - 1: continue # Tenta de novo se não for 200
                        progress_counter += 1
                        print(f"[{progress_counter}/{total_seriais}] ⚠️ Erro {response.status}: {serial}")
                        return ["N/A", serial, "ERRO API", f"Status {response.status}"]

                    data = await response.json()
                    progress_counter += 1

                    if not data.get('Wips'):
                        print(f"[{progress_counter}/{total_seriais}] 🔍 Não encontrado: {serial}")
                        return ["N/A", serial, "NÃO ENCONTRADO", "Sem dados no MES"]

                    box = None    
                    wip = data['Wips'][0]
                    hold = wip["IsOnHold"]
                    hist = wip['OperationHistories']
                    pkt = False
                    dt_obj = None
                    lastScanned = hist[0]['RouteStepName']
                    #for process in reversed(hist):
                        
                        #if process['RouteStepName'] == 'AOI-POS-BOT':
                            #pkt = True
                            
                            #dt_raw = process['StartDateTime'][:19]
                            #dt_obj = datetime.strptime(dt_raw, "%Y-%m-%dT%H:%M:%S")
                            #dt_obj = dt_obj.strftime("%m/%d/%Y %H:%M:%S")
                    
                    print(f"[{progress_counter}/{total_seriais}] ✅ OK: {serial}, {lastScanned}")
                    return [serial, str(lastScanned)]

            except (asyncio.TimeoutError, aiohttp.ClientError) as e:
                if attempt < max_retries - 1:
                    await asyncio.sleep(2) # Espera um pouco antes de tentar de novo
                    continue
                else:
                    progress_counter += 1
                    error_type = type(e).__name__
                    print(f"[{progress_counter}/{total_seriais}] ❌ Erro Crítico: {serial} ({error_type})")
                    # RETORNA A LINHA COM ERRO PARA O EXCEL
                    return ["ERRO", serial, "FALHA DE CONEXÃO"]

async def run_all(seriais, token):
    semaphore = asyncio.Semaphore(CONCURRENCY_LIMIT)
    total = len(seriais)
    # limit=None pois o Semaphore já controla o limite global
    connector = aiohttp.TCPConnector(limit=None, ssl=False)
    
    async with aiohttp.ClientSession(connector=connector) as session:
        tasks = [fetch_history(session, s, token, semaphore, total) for s in seriais]
        return await asyncio.gather(*tasks)

if __name__ == "__main__":
    caminho_original = Path(__file__).parent
    caminho_txt = caminho_original / 'seriais.txt'
    
    if not caminho_txt.exists():
        print(f"Arquivo 'seriais.txt' não encontrado em {caminho_original}")
        exit()

    with open(caminho_txt, 'r', encoding='utf-8') as f:
        seriais = [line.strip() for line in f.read().split('\n') if line.strip()]

    token = get_token()
    if not token: exit()

    print(f"🚀 Iniciando {len(seriais)} requisições com concorrência de {CONCURRENCY_LIMIT}...\n")
    start_time = datetime.now()
    
    # Executa tudo
    resultados = asyncio.run(run_all(seriais, token))
    
    print("\n💾 Gerando Excel final...")
    wb = Workbook()
    sheet = wb.active
    sheet.title = "Dados MES"
    sheet.append(['serial', 'hold?'])
    
    for row in resultados:
        # Garante que mesmo se algo der muito errado e voltar None, o Excel não quebre
        if row:
            sheet.append(row)
        else:
            sheet.append(["ERRO", "DESCONHECIDO", "FALHA", "ERRO_INTERNO_SCRIPT"])

    filename = f'serials_processados_{datetime.now().strftime("%H%M%S")}.xlsx'
    wb.save(caminho_original / filename)
    
    print("="*50)
    print(f"🏁 CONCLUÍDO EM: {datetime.now() - start_time}")
    print(f"📂 ARQUIVO: {filename}")
    print("="*50)