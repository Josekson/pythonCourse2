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

async def process_serial(session, serial, token, semaphore, total_seriais):
    global progress_counter
    serial = serial.strip()
    
    # URLs das APIs
    WIP_URL = f"{BASE_URL}api/Wips/GetWipIdBySerialNumber"
    
    max_retries = 3
    
    async with semaphore:
        for attempt in range(max_retries):
            try:
                # --- PASSO 1: PEGAR O WIP ID ---
                params_wip = {
                    "SiteName": "MANAUS",
                    "CustomerName": "SAMSUNG",
                    "SerialNumber": serial
                }
                
                async with session.get(WIP_URL, params=params_wip, headers=token, ssl=False, timeout=40) as resp1:
                    if resp1.status != 200:
                        if attempt < max_retries - 1: continue 
                        progress_counter += 1
                        return [serial, "ERRO API 1", f"Status {resp1.status}"]

                    data_wip = await resp1.json()
                    
                    # Verificação segura do WipId
                    if isinstance(data_wip, list) and len(data_wip) > 0:
                        wip_id = data_wip[0].get("WipId") or data_wip[0].get("wipId")
                    else:
                        progress_counter += 1
                        return [serial, "NÃO ENCONTRADO", "Sem WipId no JSON"]

                # --- PASSO 2: PEGAR GENEALOGY (USANDO O WIP ID) ---
                INFO_URL = f"{BASE_URL}api/Wips/{wip_id}/genealogy" 
                
                async with session.get(INFO_URL, headers=token, ssl=False, timeout=40) as resp2:
                    if resp2.status != 200:
                        if attempt < max_retries - 1: continue
                        progress_counter += 1
                        return [serial, wip_id, f"ERRO API 2: {resp2.status}"]

                    data_info = await resp2.json()
                    genealogy_list = data_info.get('WipGenealogy', [])
                    
                    material = "NÃO LOCALIZADO"
                    for item in genealogy_list:
                        if item.get("CRD") == "U1800":
                            material = item.get("MaterialName", "SEM NOME")
                            break
                    
                    progress_counter += 1
                    print(f"[{progress_counter}/{total_seriais}] ✅ OK: {serial} - {material}")
                    return [serial, wip_id, "U1800", material]

            except (asyncio.TimeoutError, aiohttp.ClientError) as e:
                if attempt < max_retries - 1:
                    await asyncio.sleep(2) # Espera antes de tentar de novo
                    continue
                else:
                    progress_counter += 1
                    print(f"[{progress_counter}/{total_seriais}] ❌ Erro Crítico: {serial} ({type(e).__name__})")
                    return [serial, "ERRO", "FALHA DE CONEXÃO"]
            
            except Exception as e:
                # Erros de lógica (ex: JSON malformado) não devem dar retry infinito
                progress_counter += 1
                return [serial, "ERRO", "ERRO DE PROCESSAMENTO", str(e)]

async def run_all(seriais, token):
    semaphore = asyncio.Semaphore(CONCURRENCY_LIMIT)
    total = len(seriais)
    connector = aiohttp.TCPConnector(limit=None, ssl=False)
    
    async with aiohttp.ClientSession(connector=connector) as session:
        tasks = [process_serial(session, s, token, semaphore, total) for s in seriais]
        return await asyncio.gather(*tasks)

if __name__ == "__main__":
    caminho_original = Path(__file__).parent
    caminho_txt = caminho_original / 'seriais.txt'
    
    if not caminho_txt.exists():
        print(f"Arquivo 'seriais.txt' não encontrado.")
        exit()

    with open(caminho_txt, 'r', encoding='utf-8') as f:
        seriais = [line.strip() for line in f.read().split('\n') if line.strip()]

    token = get_token()
    if not token: exit()

    print(f"🚀 Iniciando {len(seriais)} seriais (com até 3 tentativas cada)...\n")
    start_time = datetime.now()
    
    resultados = asyncio.run(run_all(seriais, token))
    
    # Geração do Excel
    wb = Workbook()
    sheet = wb.active
    sheet.title = "Dados MES"
    sheet.append(['Serial', 'WipID', 'Componente', 'Material Name'])
    
    for row in resultados:
        if row: sheet.append(row)

    filename = f'processado_{datetime.now().strftime("%H%M%S")}.xlsx'
    wb.save(caminho_original / filename)
    
    print("="*50)
    print(f"🏁 CONCLUÍDO EM: {datetime.now() - start_time}")
    print(f"📂 ARQUIVO: {filename}")
    print("="*50)