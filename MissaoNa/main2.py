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
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QWidget

#WATCH_DIR = Path(__file__).parent / "Testando"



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

POLL_SECONDS = os.getenv("pollSeconds").strip()
POLL_SECONDS = float(POLL_SECONDS)

DIRECT_PASS = os.getenv("directPass").strip()
DIRECT_PASS = float(DIRECT_PASS)

REQUEST_PASS = os.getenv("requestPass").strip()
REQUEST_PASS = float(REQUEST_PASS)

DIRECT_FAIL = os.getenv("directFail").strip()
DIRECT_FAIL = float(DIRECT_FAIL)

AWAIT_STEPS = os.getenv("await").strip()
AWAIT_STEPS = float(AWAIT_STEPS)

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


def is_file_ready(file_path: Path):
    """Verifica se o arquivo está pronto (não está mais sendo escrito)."""
    try:
        # Tenta abrir o arquivo em modo de append. 
        # Se falhar, é porque outro processo ainda o está escrevendo.
        with open(file_path, 'rb+') as f:
            return True
    except IOError:
        return False

def find_new_jpg(folder: Path):
    folder.mkdir(parents=True, exist_ok=True)
    for f in folder.iterdir():
        if f.is_file() and f.suffix.lower() in [".jpg", ".jpeg"]:
            # Espera até que o arquivo pare de crescer e o SO libere o acesso
            print(f"⏳ Detectado: {f.name}. Aguardando liberação do arquivo...")
            
            while True:
                if is_file_ready(f):
                    print(f"✅ Arquivo {f.name} pronto para processamento!")
                    return f
                
                # Se ainda estiver sendo escrito, aguarda um pouco antes de tentar de novo
                sleep(1) 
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

class ImageWindow(QWidget):
    def __init__(self, image_path):
        super().__init__()
        self.setWindowTitle("Inspeção de Placa")
        
        # Garante que a janela não tenha bordas e fique no topo
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        label = QLabel()
        pixmap = QPixmap(str(image_path))
        
        # Redimensiona para o tamanho da tela atual
        screen_size = QApplication.primaryScreen().size()
        label.setPixmap(pixmap.scaled(
            screen_size, 
            Qt.KeepAspectRatio, 
            Qt.SmoothTransformation
        ))
        label.setAlignment(Qt.AlignCenter)
        self.setStyleSheet("background-color: black;")
        
        layout.addWidget(label)
        self.showFullScreen()
        
        # Força o sistema operacional a processar a exibição desta janela específica
        QApplication.processEvents()
        pyautogui.moveTo(LARGURA - 5, ALTURA - 5)
        sleep(AWAIT_STEPS)
        #pyautogui.press('f11')


def perguntar_pass_real():
    """
    Abre um pop-up perguntando se a falha é real.
    Retorna True para 'Sim' e False para 'Não'.
    """
    msg_box = QMessageBox()

    msg_box.setWindowFlags( Qt.WindowTitleHint | Qt.CustomizeWindowHint)

    msg_box.setWindowTitle("Validação de Falha")
    msg_box.setText("O sistema detectou um pass.")
    msg_box.setInformativeText("Essa PASS é real?")
    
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
        return True
        queue_array_dict = ReqRoute.json()[0]["InQueueRouteSteps"]
        len_queue_array_dict = len(queue_array_dict)
        print('checkRoute:',len_queue_array_dict)
        if len_queue_array_dict == 0:
             return True
        for queue in queue_array_dict:
            print(queue["InQueueRouteStepName"])
            if queue["InQueueRouteStepName"] == STEPNAME or queue["InQueueRouteStepName"] =='Preparacao Lavagem' or queue["InQueueRouteStepName"] =='Microscopio Retrabalho' or queue["InQueueRouteStepName"]=="IM Repair":
                print(queue["InQueueRouteStepName"])
                print("ROTA OK")
                return True
        queue = queue["InQueueRouteStepName"]
        print('PLACA FORA DA FILA. A PLACA ESTÁ NA FILA DE:',queue["InQueueRouteStepName"])
    except Exception:
        return True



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


def ok2start(token,serial,resource):
    urlOk2Start = BASE_URL + f"api/Wips/oktostart"
    params = {
        "serialNumber":serial,
        "resourceName":resource
    }
    RequrlOk2Start = requests.get(urlOk2Start,params=params,headers=token,timeout=30,verify=False)
    if RequrlOk2Start.status_code != 200:
        return False
    response =  RequrlOk2Start.json()
    ok2startBool = response["Result"]["OkToStart"]
    print("OK NA ROTA? ",ok2startBool)
    print("TIPO DO OK NA ROTA? ",type(ok2startBool))
    isPanel = len(response["Result"]["WipsData"])
    print("IS PANEL? ",isPanel)
    if (isPanel>1) or not ok2startBool:
        return None
    return True


def complet(wipId,token):
    urlWipCompletPass = BASE_URL + f"api/Wips/{wipId}/complete"
    body = {
        "wipId": wipId,
        "isSingleWipMode": True
    }

    ReqWipComplet = requests.post(urlWipCompletPass,json=body,headers=token,verify=False)
    print(ReqWipComplet.status_code)
    print('TEXTO complet:',ReqWipComplet.text)
    if ReqWipComplet.status_code != 200:
        return False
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

def addDefects(wipId,token,reason,crd):
    urlWipCompletFail = BASE_URL + f"api/Wips/{wipId}/AddDefects"
    body = {
            "wipId": wipId,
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
    if ReqWipComplet.status_code == 400:
        print('printando halbim')
        body["defects"][0]["defectCRD"] = "HALBIM"
        print(body)
        ReqWipComplet = requests.post(urlWipCompletFail,json=body,headers=token,verify=False)
        print(ReqWipComplet.status_code)
        print(ReqWipComplet.text)
        if ReqWipComplet.status_code != 200:
            return False
        return ReqWipComplet.json()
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
            return None
        wipStart(wip,resource,token,jig)
        complet(wip,token)
        return True    
    return False


def sendFail2Mes(serial, token, resource,reason,STEPNAME,jig="",crd=""):
    if CheckRoute(serial, token,STEPNAME):
        wip = getWipId(serial, token)
        listDefects = ListDefectsByWipId(wip,token)
        print(listDefects)
        if len(listDefects)>0:
            return None
        wipStart(wip,resource,token,jig)
        addDefects(wip,token,reason,crd)
        complet(wip,token)
        return True
    return False

# =========================
# ✅ NOVA TELA DE RESULTADO
# =========================
class ResultDialog(QDialog):
    def __init__(self, is_pass: int, msg=None):
        super().__init__()
        self.setWindowTitle("Resultado da Inspeção")
        self.setFixedSize(600, 400)
        
        # Remove a barra de fechar para o operador não intervir
        self.setWindowFlags(Qt.Window | Qt.WindowTitleHint | Qt.CustomizeWindowHint)

        layout = QVBoxLayout(self)
        self.label = QLabel()
        self.label.setAlignment(Qt.AlignCenter)
        
        # Configura cor e texto baseado no resultado
        if is_pass==1:
            self.label.setText("PASS")
            self.setStyleSheet("background-color: green; color: white; font-size: 80px; font-weight: bold;")
        elif is_pass==2:
            self.label.setText("MIC COM IMPUREZA(S)")
            self.setStyleSheet("background-color: red; color: white; font-size: 40px; font-weight: bold;")

        elif is_pass==3:
            self.label.setText(f"PLACA FORA DA FILA. \nA PLACA ESTÁ NA FILA DE: {msg}")
            self.setStyleSheet("background-color: red; color: white; font-size: 25px; font-weight: bold;")
        
        elif is_pass==4:
            self.label.setText(f"PLACA COM FALHA EM ABERTA. \nPOR FAVOR DIRECIONE PARA O REPARO.")
            self.setStyleSheet("background-color: red; color: white; font-size: 25px; font-weight: bold;")
        else:
            self.label.setText(f"PLACA NÃO FOI DESPANELIZADA \nOU NÃO ESTÁ NA FILA PARA MICROSCÓPIO!\nPOR FAVOR VERIFIQUE!")
            self.setStyleSheet("background-color: red; color: white; font-size: 25px; font-weight: bold;")

        layout.addWidget(self.label)

        # Fecha a tela automaticamente após 3 segundos (3000 milissegundos)
        QTimer.singleShot(3000, self.accept)

def show_result_screen(is_pass: int,msg=None):
    """Função auxiliar para chamar a tela"""
    dlg = ResultDialog(is_pass,msg)
    dlg.exec()


def open_image_normal(image_path: Path):
    os.startfile(str(image_path))
    sleep(AWAIT_STEPS)
    pyautogui.moveTo(LARGURA - 5, ALTURA - 5)
    sleep(AWAIT_STEPS)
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
    global nok_score
    body = {"state": 2}
    req = requests.post(JABIL_EYE_URL, verify=False, json=body)
    if req.status_code != 200:
        print("Falha ao iniciar a Jabil Eye")
        return None

    json_response = req.json()
    ok_score = json_response['program_jobs'][0]['job_tasks'][0]['task_output'][0]['score']
    nok_score = json_response['program_jobs'][0]['job_tasks'][0]['task_output'][1]['score']
    return ok_score



def main():
    clear_directory(WATCH_DIR)
    print("✅ Vigiando:", WATCH_DIR)
    
    while True:
        queue = None
        nok_score=None
        new_file = find_new_jpg(WATCH_DIR)
        if new_file:
            print(f"📥 Novo arquivo detectado: {new_file}")
            serial = ask_serial()
            if not serial:
                clear_directory(WATCH_DIR)
                print("⚠️ Serial não informado (ou janela fechada). Ignorando arquivo por enquanto.")
                sleep(POLL_SECONDS)
                continue

            print("✅ Serial recebido:", serial)

            print("VERIFICANDO SE SERIAL ESTÁ DESPANELIZADO:")
            
            ok2start_ = ok2start(TOKEN,serial,RESOURCE)
            if ok2start_ is None:
                clear_directory(WATCH_DIR)
                show_result_screen(is_pass=5)
                print("PLACA NÃO ESTÁ DESPANELIZADA!")
                sleep(POLL_SECONDS)
                continue
            print("SERIAL OK")


            print("ABRINDO IMAGEM")
            img_win = ImageWindow(new_file) 
            img_win.show()
            QApplication.processEvents()

            # ✅ pede serial antes de seguir

            #open_image_normal(new_file)
            sleep(AWAIT_STEPS)

            program_result = request2jabilEye()
            print('SCORE OK: ',program_result)

            sleep(AWAIT_STEPS)
            #close_photos()
            img_win.close() 
            print("Imagem de inspeção encerrada.")

            # ENVIA PASS DIRETO
            if program_result>=DIRECT_PASS:
                print('PASSEI PELO PASS!')
                inspection_result_pass = sendPass2Mes(serial,TOKEN,RESOURCE,STEPNAME)
                
                if inspection_result_pass:
                    print('PASSEI PELO PASS 2!')
                    show_result_screen(is_pass=1)
                    print("Placa com MIC OK!")
                elif inspection_result_pass is None:
                    show_result_screen(is_pass=4)
                    print(inspection_result_pass)
                else:
                    show_result_screen(is_pass=3,msg=queue)
                    

            
            # PERGUNTA PARA VERIFICAR SE DEU PASS
            elif REQUEST_PASS < program_result < DIRECT_PASS:
                realPass = perguntar_pass_real()
                if realPass:
                    inspection_result_pass = sendPass2Mes(serial,TOKEN,RESOURCE,STEPNAME)
                    print(inspection_result_pass)
                    if inspection_result_pass:
                        print('PASSEI PELO PASS 2!')
                        show_result_screen(is_pass=1)
                        print("Placa com MIC OK!")
                    elif inspection_result_pass is None:
                        show_result_screen(is_pass=4)
                        print(inspection_result_pass)
                    else:
                        show_result_screen(is_pass=3,msg=queue)
                else:
                    inspection_result_fail = sendFail2Mes(serial,TOKEN,RESOURCE,REASON,STEPNAME,crd=CRD)
                    if inspection_result_fail:
                        show_result_screen(is_pass=2)
                        print("Placa contem impurezas")
                    
                    elif inspection_result_fail is None:
                        show_result_screen(is_pass=4)

                    else:
                        show_result_screen(is_pass=3,msg=queue)
            
            elif program_result<=DIRECT_FAIL:
                inspection_result_fail = sendFail2Mes(serial,TOKEN,RESOURCE,REASON,STEPNAME,crd=CRD)
                if inspection_result_fail:
                    show_result_screen(is_pass=2)
                    print("Placa contem impurezas")
                elif inspection_result_fail is None:
                        show_result_screen(is_pass=4)
                else:
                    show_result_screen(is_pass=3,msg=queue)
            
            else:
                realFail = perguntar_falha_real()
                if realFail:
                    inspection_result_fail = sendFail2Mes(serial,TOKEN,RESOURCE,REASON,STEPNAME,crd=CRD)
                    if inspection_result_fail:
                        show_result_screen(is_pass=2)
                        print("Placa contem impurezas")
                    elif inspection_result_fail is None:
                        show_result_screen(is_pass=4)
                    else:
                        show_result_screen(is_pass=3,msg=queue)

                else:
                    inspection_result_pass = sendPass2Mes(serial,TOKEN,RESOURCE,STEPNAME)
                    print(inspection_result_pass)
                    if inspection_result_pass:
                        print('PASSEI PELO PASS 2!')
                        show_result_screen(is_pass=1)
                        print("Placa com MIC OK!")
                    elif inspection_result_pass is None:
                        show_result_screen(is_pass=4)
                    else:
                        show_result_screen(is_pass=3,msg=queue)
            
            
            sleep(AWAIT_STEPS)
            clear_directory(WATCH_DIR)

            print("program_result:", program_result)

        sleep(POLL_SECONDS)

if __name__ == "__main__":
    # ✅ PySide precisa de QApplication
    app = QApplication([])
    
    main()
