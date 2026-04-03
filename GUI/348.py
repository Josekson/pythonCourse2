from PySide6.QtWidgets import (QApplication,QPushButton,
                               QMainWindow,QGridLayout,
                               QWidget, QLineEdit)

from PySide6.QtCore import Slot
import requests
import sys


User = "SVCMAN_TESTSAM"
Password = "kBSlykcsj75)!QL95R\\]r'{,i"
URL = "https://man-prd.jemsms.corp.jabil.org/api-external-api/"


class MyWindow(QMainWindow):
    def __init__(self,parent=None): 
        super().__init__(parent)


        self.input_usuario = QLineEdit()
        self.input_usuario.setPlaceholderText("Digite o usuário...") # Texto de fundo
        self.input_usuario.setStyleSheet('font-size:20px; padding: 5px;')

        # Botão 1
        self.botao1 = QPushButton('Botao 1')
        self.botao1.setStyleSheet('font-size:80px')
        self.botao1.clicked.connect(self.atrasar_token(User,Password,URL))
        
        # Botão 2
        self.botao2 = QPushButton('Botao 2')
        self.botao2.setStyleSheet('font-size:40px')
        
        # Botão 3
        self.botao3 = QPushButton('Botao 3')
        self.botao3.setStyleSheet('font-size:40px')

        self.central_widgets = QWidget()
        self.layout_ = QGridLayout()

        self.setCentralWidget(self.central_widgets)
        self.central_widgets.setLayout(self.layout_)

        self.layout_.addWidget(self.botao1,1,1,1,2)
        self.layout_.addWidget(self.botao2,2,1)
        self.layout_.addWidget(self.botao3,2,2)
        self.layout_.addWidget(self.input_usuario,3,1,1,2)

        self.setWindowTitle('EU SEREI O NOVO JEMSms')

        status_bar = self.statusBar()
        status_bar.showMessage('Treino do Josekson')

    @Slot()
    def get_token(self,user,pwd,BASE_URL):
        url = BASE_URL+"api/user/adsignin"
        r = requests.get(url, auth=(user,pwd),verify=False)
        print(r.status_code)
        if r.status_code != 200:
            return False
        print("CREDENCIAIS VÁLIDAS")
        return {"Cookie":r.text}
    
    @Slot()
    def atrasar_token(self,user,pwd,BASE_URL):
        def inner():
            self.get_token(user,pwd,BASE_URL)
        return inner
    

if __name__=='__main__':
    app = QApplication()
    myWindow = MyWindow().show()
    app.exec()