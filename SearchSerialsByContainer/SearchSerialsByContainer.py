import asyncio
import aiohttp
import os
import requests
import urllib3
from datetime import datetime
from pathlib import Path
import sys
from openpyxl import Workbook
from dotenv import load_dotenv

# --- CONFIGURAÇÕES INICIAIS ---
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
load_dotenv()

if getattr(sys, 'frozen', False):
    caminho_original = Path(sys.executable).parent
else:
    caminho_original = Path(__file__).parent

BASE_URL = os.getenv('URL')
USER = os.getenv('User')
PWD = os.getenv('Password')
CONCURRENCY_LIMIT = 20 

def get_token():
    url = f"{BASE_URL}api/user/adsignin"
    try:
        r = requests.get(url, auth=(USER, PWD), verify=False, timeout=15)
        if r.status_code == 200:
            print("✅ CONECTADO AO MES 4.0")
            return {"Cookie": r.text}
    except Exception as e:
        print(f"❌ Erro no Login: {e}")
    return None

async def fetch_container_serials(session, container_id, token, semaphore):
    """Busca apenas a lista de seriais de um container (Pallet ou Box)"""
    url = f"{BASE_URL}api/containers/containerhierarchy/contents/external"
    params = {"SiteCode": "MAN", "Container": container_id}
    
    async with semaphore:
        for attempt in range(3): # 3 tentativas por container
            try:
                async with session.get(url, params=params, headers=token, ssl=False, timeout=40) as resp:
                    if resp.status != 200:
                        if attempt < 2: continue
                        return [[container_id, "ERRO API", f"Status {resp.status}"]]
                    
                    data = await resp.json()
                    
                    if data.get('ContainerStatus') == 'Scrapped':
                        return [[container_id, "SCRAPPED", "N/A"]]

                    results = []
                    # Se tiver ChildContainers (Palete), percorre as caixas. 
                    # Se não, usa o próprio container (Box).
                    sub_containers = data.get('ChildContainers')
                    if not sub_containers:
                        sub_containers = [data]

                    for container in sub_containers:
                        box_name = container.get('ContainerNumber')
                        serials = container.get('ContainerDetails', {}).get('WIPSerialNumbers', [])
                        
                        for s in serials:
                            results.append([container_id, box_name, s.get('SerialNumber')])
                    
                    print(f"✅ Container {container_id}: {len(results)} seriais encontrados.")
                    return results

            except Exception as e:
                if attempt < 2:
                    await asyncio.sleep(2)
                    continue
                return [[container_id, "ERRO CRÍTICO", str(e)]]

async def run_all(container_list, token):
    semaphore = asyncio.Semaphore(CONCURRENCY_LIMIT)
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_container_serials(session, c, token, semaphore) for c in container_list]
        return await asyncio.gather(*tasks)

if __name__ == "__main__":
    print('Created by: Josekson Gonçalves da Silva')
    
    caminho_txt = caminho_original / 'paletes.txt'
    if not caminho_txt.exists():
        print(f"❌ Arquivo 'paletes.txt' não encontrado em {caminho_original}")
        sys.exit()

    with open(caminho_txt, 'r') as f:
        lista_paletes = [line.strip() for line in f if line.strip()]

    token_mes = get_token()
    if not token_mes:
        sys.exit()

    print(f"🚀 Iniciando extração de {len(lista_paletes)} containers...")
    start_time = datetime.now()

    # Execução assíncrona
    todos_resultados = asyncio.run(run_all(lista_paletes, token_mes))

    # Gerar Excel
    wb = Workbook()
    ws = wb.active
    ws.title = "Lista de Seriais"
    ws.append(['Container Origem', 'Box/Sub-Container', 'Serial Number'])

    for container_data in todos_resultados:
        for row in container_data:
            ws.append(row)

    file_name = f'lista_seriais_{datetime.now().strftime("%H%M%S")}.xlsx'
    wb.save(caminho_original / file_name)

    print("="*50)
    print(f"🏁 CONCLUÍDO EM: {datetime.now() - start_time}")
    print(f"📂 ARQUIVO: {file_name}")
    print("="*50)