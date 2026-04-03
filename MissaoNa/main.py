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
from PySide6.QtWidgets import (QApplication, 
                               QDialog, 
                               QVBoxLayout, 
                               QLabel, 
                               QLineEdit, 
                               QPushButton, 
                               QMessageBox)

from PySide6.QtCore import Qt, QTimer


#WATCH_DIR = Path(__file__).parent / "Testando"
POLL_SECONDS = 0.5


load_dotenv()
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


USER = os.getenv('User').strip()
PWD = os.getenv('Password').strip()
REASON = os.getenv("reason").strip()
CRD = os.getenv("crd").strip()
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


def close_photos():
    candidates = [
        "Microsoft.Photos.exe",
        "Photos.exe",
        "MicrosoftPhotos.exe",
        "Microsoft.PhotosApp.exe",
        "MicrosoftPhotosApp.exe"
    ]

    closed_any = False

    for proc in candidates:
        r = subprocess.run(
            ["taskkill", "/F", "/IM", proc],
            capture_output=True,
            text=True,
            shell=False
        )

        if r.returncode == 0:
            print(f"✅ Fechei: {proc}")
            closed_any = True

    return closed_any


def clear_directory(folder: Path):
    #folder.mkdir(parents=True, exist_ok=True)
    for f in folder.iterdir():
        if f.is_file():
            try:
                f.unlink()
                print(f"🗑️ Apagado: {f.name}")
            except Exception as e:
                print(f"⚠️ Não consegui apagar {f.name}: {e}")


def find_new_jpg(folder: Path):
    folder.mkdir(parents=True, exist_ok=True)
    for f in folder.iterdir():
        if f.is_file() and f.suffix.lower() in [".jpg", ".jpeg"]:
            return f
    return None

def perguntar_falha_real():
    """
    Abre um pop-up perguntando se a falha é real.
    Retorna True para 'Sim' e False para 'Não'.
    """
    msg_box = QMessageBox()

    msg_box.setWindowFlags( Qt.WindowTitleHint | Qt.CustomizeWindowHint)

    msg_box.setWindowTitle("Validação de Falha")
    msg_box.setText("O sistema detectou uma falha.")
    msg_box.setInformativeText("Essa falha é real?")
    
    # Adiciona os botões Sim e Não em Português
    btn_sim = msg_box.addButton("Sim", QMessageBox.YesRole)
    btn_nao = msg_box.addButton("Não", QMessageBox.NoRole)
    
    msg_box.setIcon(QMessageBox.Question)
    msg_box.exec()
    
    if msg_box.clickedButton() == btn_sim:
        return True
    return False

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


def CheckRoute(serial, token,STEPNAME):
    urlRoute = BASE_URL + f"api/Wips/getWipInformationBySerialNumber"
    params = {
        "SiteName":"MANAUS",
        "SerialNumber":serial
    }
    ReqRoute = requests.get(urlRoute,params=params,headers=token,timeout=30,verify=False)
    if ReqRoute.status_code != 200:
        return False
    try:
        global queue
        queue_array_dict = ReqRoute.json()[0]["InQueueRouteSteps"]
        len_queue_array_dict = len(queue_array_dict)
        print('checkRoute:',len_queue_array_dict)
        if len_queue_array_dict == 0:
             return True
        for queue in queue_array_dict:
            print(queue["InQueueRouteStepName"])
            if queue["InQueueRouteStepName"] == STEPNAME:
                print(queue["InQueueRouteStepName"])
                print("ROTA OK")
                return True
        print('PLACA FORA DA FILA. A PLACA ESTÁ NA FILA DE:',queue["InQueueRouteStepName"])
    except Exception:
        return False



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
    print(ReqWipComplet.status_code)
    return ReqWipComplet.json()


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

def completFail(wipId,token,reason,crd):
    urlWipCompletFail = BASE_URL + f"api/Wips/{wipId}/complete"
    body = {
            "wipId": wipId,
            "isSingleWipMode": True,
            "defects": 
            [
                {
                "defectName": reason,
                "defectCRD": crd,
                }
        ]
}
    
    print(body)
    ReqWipComplet = requests.post(urlWipCompletFail,json=body,headers=token,verify=False)
    print(ReqWipComplet.status_code)
    print(ReqWipComplet.text)
    if ReqWipComplet.status_code != 200:
        return False
    print(ReqWipComplet.status_code)
    return ReqWipComplet.json()


def sendPass2Mes(serial, token, resource,STEPNAME,jig=""):
    if CheckRoute(serial, token,STEPNAME):    
        wip = getWipId(serial, token)
        listDefects = ListDefectsByWipId(wip,token)
        print(listDefects)
        if len(listDefects)>0:
                for i in listDefects:
                    print(i)
                    wipStart(wip,resource,token)
                    defectId=i['IndictmentId']
                    #print(defectId)
                    addrework(wip,token,defectId)
        wipStart(wip,resource,token,jig)
        completPass(wip,token)
        return True
    
    return False


def sendFail2Mes(serial, token, resource,reason,STEPNAME,jig="",crd=""):
    if CheckRoute(serial, token,STEPNAME):
        wip = getWipId(serial, token)
        wipStart(wip,resource,token,jig)
        completFail(wip,token,reason,crd)
        return True
    return False

# =========================
# ✅ NOVA TELA DE RESULTADO
# =========================
class ResultDialog(QDialog):
    def __init__(self, is_pass: bool):
        super().__init__()
        self.setWindowTitle("Resultado da Inspeção")
        self.setFixedSize(600, 400)
        
        # Remove a barra de fechar para o operador não intervir
        self.setWindowFlags(Qt.Window | Qt.WindowTitleHint | Qt.CustomizeWindowHint)

        layout = QVBoxLayout(self)
        self.label = QLabel()
        self.label.setAlignment(Qt.AlignCenter)
        
        # Configura cor e texto baseado no resultado
        if is_pass:
            self.label.setText("PASS")
            self.setStyleSheet("background-color: green; color: white; font-size: 80px; font-weight: bold;")
        else:
            self.label.setText("MIC COM IMPUREZA(S)")
            self.setStyleSheet("background-color: red; color: white; font-size: 40px; font-weight: bold;")
            
        layout.addWidget(self.label)

        # Fecha a tela automaticamente após 3 segundos (3000 milissegundos)
        QTimer.singleShot(3000, self.accept)

def show_result_screen(is_pass: bool):
    """Função auxiliar para chamar a tela"""
    dlg = ResultDialog(is_pass)
    dlg.exec()


def open_image_normal(image_path: Path):
    os.startfile(str(image_path))
    sleep(1)
    pyautogui.moveTo(LARGURA - 5, ALTURA - 5)
    sleep(1)
    pyautogui.press('f11')


# =========================
# ✅ PYSide: Tela do Serial
# =========================
class SerialDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Serial da Placa")
        self.setFixedSize(420, 170)

        layout = QVBoxLayout(self)

        title = QLabel("Digite/Escaneie o SERIAL e pressione ENTER ou OK")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Serial...")
        self.input.setFocus()
        layout.addWidget(self.input)

        self.btn_ok = QPushButton("OK")
        layout.addWidget(self.btn_ok)

        # Enter confirma
        self.input.returnPressed.connect(self.accept)
        # Botão confirma
        self.btn_ok.clicked.connect(self.accept)

    def serial(self) -> str:
        return self.input.text().strip()


def ask_serial() -> str | None:
    """
    Abre a janela modal e retorna o serial.
    Retorna None 
     o usuário fechar a janela.
    """
    dlg = SerialDialog()
    result = dlg.exec()  # bloqueia aqui até OK ou fechar

    if result == QDialog.Accepted:
        s = dlg.serial()
        if s:
            return s
        return None

    return None
# =========================


def request2jabilEye():
    body = {"state": 2}
    req = requests.post(JABIL_EYE_URL, verify=False, json=body)
    if req.status_code != 200:
        print("Falha ao iniciar a Jabil Eye")
        return None

    json_response = req.json()
    return json_response['program_execution']['execution_result']


def main():
    clear_directory(WATCH_DIR)
    print("✅ Vigiando:", WATCH_DIR)
    
    while True:
        new_file = find_new_jpg(WATCH_DIR)
        if new_file:
            print(f"📥 Novo arquivo detectado: {new_file.name}")

            # ✅ pede serial antes de seguir
            serial = ask_serial()
            if not serial:
                print("⚠️ Serial não informado (ou janela fechada). Ignorando arquivo por enquanto.")
                sleep(POLL_SECONDS)
                continue

            print("✅ Serial recebido:", serial)
            
            open_image_normal(new_file)
            sleep(0.8)

            program_result = request2jabilEye()
            print(program_result)
            if program_result != 2:
                realFail = perguntar_falha_real()
                
                if not realFail:
                    inspection_result_pass = sendPass2Mes(serial,TOKEN,RESOURCE,STEPNAME)
                    print(inspection_result_pass)
                    if inspection_result_pass:
                        print('PASSEI PELO PASS 2!')
                        show_result_screen(is_pass=True)
                        print("Placa com MIC OK!")

                if realFail:
                    inspection_result_fail = sendFail2Mes(serial,TOKEN,RESOURCE,REASON,STEPNAME,crd=CRD)
                    if inspection_result_fail:
                        show_result_screen(is_pass=False)
                        print("Placa contem impurezas")
                        
            if program_result == 2:
                print('PASSEI PELO PASS!')
                inspection_result_pass = sendPass2Mes(serial,TOKEN,RESOURCE,STEPNAME)
                print(inspection_result_pass)
                if inspection_result_pass:
                    print('PASSEI PELO PASS 2!')
                    show_result_screen(is_pass=True)
                    print("Placa com MIC OK!")
            

            sleep(0.8)
            close_photos()
            
            
            sleep(0.8)
            clear_directory(WATCH_DIR)

            print("program_result:", program_result)

        sleep(POLL_SECONDS)

if __name__ == "__main__":
    # ✅ PySide precisa de QApplication
    app = QApplication([])
    main()
