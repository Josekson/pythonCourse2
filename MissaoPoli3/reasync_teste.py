import asyncio
import aiohttp
import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from openpyxl import Workbook
import requests
import urllib3
import sys
# --- PARTE PRESERVADA ---
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# Configurações de Concorrência
CONCURRENCY_LIMIT = 50

# URLs baseadas na sua alteração


# --- 1. BUSCAR TOKEN (Sincrono) ---
def get_token():
    print("🔑 Obtendo Token...")
    try:
        # Usando as variáveis USER e PWD do seu .env
        r = requests.get(TOKEN_URL, auth=(USER, PWD), verify=False, timeout=15)
        if r.status_code == 200:
            print("✅ LOGIN REALIZADO COM SUCESSO")
            return {"Cookie": r.text}
    except Exception as e:
        print(f"❌ Erro no Login: {e}")
    return None

# --- 2. LOGICA POR SERIAL (CADEIA DE REQUISIÇÕES) ---
async def process_serial(session, serial, token, semaphore):
    async with semaphore:
        try:
            # --- PASSO A: Pegar o WIP ID ---
            wip_id = None
            params_wip = {
                "SiteName": "MANAUS",
                "CustomerName": "SAMSUNG",
                "SerialNumber": serial
            }
            
            async with session.get(WIP_URL, params=params_wip, headers=token, ssl=False, timeout=30) as resp:
                if resp.status == 200:
                    data_wip = await resp.json()
                    wip_id = data_wip[0]["WipId"]
                    
                    # Tratamento para lista ou objeto direto
                    #if isinstance(data_wip, list) and len(data_wip) > 0:
                    #    wip_id = data_wip[0].get("wipId")
                    #elif isinstance(data_wip, dict):
                    #    wip_id = data_wip.get("wipId")

            if not wip_id:
                print(f"⚠️ WIP ID não encontrado para: {serial}")
                return [serial, "N/A", "N/A", "WIP_ID_NOT_FOUND"]

            # --- PASSO B: Pegar Genealogy usando o WIP ID ---
            # A URL é montada dinamicamente com o wip_id obtido acima
            INFO_URL = f"{BASE_URL}api/Wips/{wip_id}/genealogy" 
            
            async with session.get(INFO_URL, headers=token, ssl=False, timeout=30) as resp_info:
                if resp_info.status == 200:
                    data_info = await resp_info.json()
                    
                    # Pega a lista de genealogia (ajuste a chave 'WipGenealogy' se necessário)
                    genealogy_list = data_info.get('WipGenealogy', [])
                    
                    material_encontrado = "NÃO LOCALIZADO"
                    crd_alvo = "U1800"
                    
                    # Busca o CRD específico dentro da lista
                    for item in genealogy_list:
                        if item.get("CRD") == crd_alvo:
                            material_encontrado = item.get("MaterialName", "SEM NOME")
                            
                            break
                    
                    print(f"✅ {serial} processado com PartNumber {material_encontrado}.")
                    return [serial, wip_id, crd_alvo, material_encontrado]
                
                return [serial, wip_id, "ERRO API", f"Status {resp_info.status}"]

        except Exception as e:
            return [serial, "ERRO", "EXCEPTION", str(e)]

# --- 3. ORQUESTRADOR ---
async def run_main(lista_seriais, token):
    semaphore = asyncio.Semaphore(CONCURRENCY_LIMIT)
    connector = aiohttp.TCPConnector(limit=None, ssl=False)
    
    async with aiohttp.ClientSession(connector=connector) as session:
        tasks = [process_serial(session, s, token, semaphore) for s in lista_seriais]
        return await asyncio.gather(*tasks)

# --- 4. EXECUÇÃO PRINCIPAL ---
if __name__ == "__main__":
    if getattr(sys, 'frozen', False):
        # Se for executável, pega a pasta onde o .exe está
        caminho_original = Path(sys.executable).parent
    else:
        # Se for script, pega a pasta do arquivo .py
        caminho_original = Path(__file__).parent

    caminho_txt = caminho_original / 'seriais.txt'
    caminho_env = caminho_original / '.env'

    load_dotenv(dotenv_path=caminho_env)
    
    # Atualiza as variáveis após carregar o .env do caminho certo
    BASE_URL = os.getenv('URL')
    USER = os.getenv('User')
    PWD = os.getenv('Password')
    TOKEN_URL = f"{BASE_URL}api/user/adsignin"
    WIP_URL = f"{BASE_URL}api/Wips/GetWipIdBySerialNumber"


    if not caminho_txt.exists():
        print(f"❌ Arquivo 'seriais.txt' não encontrado em {caminho_original}")

    with open(caminho_txt, 'r', encoding='utf-8') as f:
        seriais = [line.strip() for line in f.read().split('\n') if line.strip()]

    meu_token = get_token()
    
    if meu_token:
        print(f"🚀 Iniciando {len(seriais)} seriais com limite de {CONCURRENCY_LIMIT} conexões...")
        start_time = datetime.now()
        
        # Roda o loop assíncrono
        resultados = asyncio.run(run_main(seriais, meu_token))
        
        print("\n💾 Gerando Excel final...")
        wb = Workbook()
        sheet = wb.active
        sheet.title = "Dados MES"
        
        # Cabeçalhos do Excel
        sheet.append(['Serial', 'WipID', 'Componente', 'Material Name'])
        
        for row in resultados:
            sheet.append(row)

        filename = f'processado_{datetime.now().strftime("%H%M%S")}.xlsx'
        wb.save(caminho_original / filename)
        
        print("="*50)
        print(f"🏁 CONCLUÍDO EM: {datetime.now() - start_time}")
        print(f"📂 ARQUIVO: {filename}")
        print("="*50)