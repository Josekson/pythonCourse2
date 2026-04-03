import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
from time import sleep
texto = ""
BASE_URL = "https://man-prd.jemsms.corp.jabil.org/api-external-api/" 

def get_token():
    url = BASE_URL+"api/user/adsignin"
    r = requests.get(url, auth=("SVCMAN_TESTSAM","kBSlykcsj75)!QL95R\\]r'{,i"),verify=False)
    token = r.text
    
    return token

token = get_token()  # valor do UserToken
cookies = {"Cookie": token}
print(cookies)

wip_info_url = BASE_URL + "api/Wips/GetWipInformationBySerialNumber"

texto_linhas = []

with requests.Session() as s:
    s.verify = False
    s.cookies.update(cookies)

    with open(r"C:\Users\4211331\OneDrive - Jabil\Documents\fernanda.txt", "r", encoding="utf-8") as f:
        for line in f:
            serial = line.strip()
            if not serial:
                continue

            params = {
                "SiteName": "MANAUS",
                "CustomerName": "SAMSUNG",
                "SerialNumber": serial
            }

            r1 = s.get(wip_info_url, params=params, headers=cookies,timeout=30)
            if r1.status_code != 200:
                print("Erro WIP:", r1.status_code, serial, r1.text[:200])
                continue

            wip_list = r1.json()
            if not wip_list:
                continue

            wip_id = str(wip_list[0].get("WipId", "")).strip()
            if not wip_id:
                continue

            gene_url = BASE_URL + f"api/Wips/{wip_id}/genealogy"
            r2 = s.get(gene_url, headers=cookies, timeout=30)
            if r2.status_code != 200:
                print("Erro genealogy:", r2.status_code, serial, r2.text[:200])
                continue

            genealogy = r2.json().get("WipGenealogy", [])
            achou = next((x for x in genealogy if x.get("CRD") == "U1800"), None)

            if achou and "InventoryID" in achou:
                inv = str(achou["InventoryID"])
                print(f"Serial: {serial} e InventoryID: {inv}")
                texto_linhas.append(f"{serial}, {inv}")

print("\n".join(texto_linhas))

