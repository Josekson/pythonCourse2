import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QLineEdit, QPushButton, QLabel, QStatusBar,QMessageBox)
from PySide6.QtCore import Qt, QTimer
from mesRequestes import main
from PySide6.QtCore import Slot

class ScannerWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Configurações da Janela Principal
        self.setWindowTitle("Sistema de Checkout - Scan Sequencial")
        self.setFixedSize(450, 300)
        
        # Widget Central (Obrigatório em QMainWindow)
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        # Layout Principal
        self.layout = QVBoxLayout(self.central_widget)
        self.layout.setSpacing(15)
        self.layout.setContentsMargins(30, 30, 30, 30)

        # Labels e Inputs
        self.label_info = QLabel("### AGUARDANDO PRIMEIRO SCAN")
        self.label_info.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.label_info)

        self.input_1 = QLineEdit()
        self.input_1.setPlaceholderText("DIGITE O PALLET...")
        self.input_1.setStyleSheet("font-size: 16px; padding: 8px;")
        self.layout.addWidget(self.input_1)

        self.input_2 = QLineEdit()
        self.input_2.setPlaceholderText("DIGITE A ECN...")
        self.input_2.setStyleSheet("font-size: 16px; padding: 8px;")
        self.layout.addWidget(self.input_2)

        # Botão de Ação
        self.btn_processar = QPushButton("PROCESSAR DADOS")
        self.btn_processar.setStyleSheet("""
            QPushButton {
                background-color: #2ecc71; 
                color: white; 
                font-weight: bold; 
                height: 40px;
                border-radius: 5px;
            }
            QPushButton:pressed { background-color: #27ae60; }
        """)
        self.layout.addWidget(self.btn_processar)

        # Barra de Status (Vantagem do QMainWindow)
        self.setStatusBar(QStatusBar())
        self.statusBar().showMessage("Created By: Josekson Gonçalves da Silva")

        # Conexões de Sinais
        self.input_1.returnPressed.connect(self.ao_escanear_primeiro)
        self.input_2.returnPressed.connect(self.ao_escanear_segundo)
        self.btn_processar.clicked.connect(self._makeSlot(main,self.input_1,self.input_2))

        # Foco inicial
        self.input_1.setFocus()

    def ao_escanear_primeiro(self):
        if self.input_1.text().strip():
            self.input_2.setFocus()
            self.label_info.setText("### AGUARDANDO SEGUNDO SCAN")
            #self.statusBar().showMessage("QR Code 1 lido com sucesso.")

    def ao_escanear_segundo(self):
        if self.input_2.text().strip():
            #self.statusBar().showMessage("QR Code 2 lido. Processando...")
            # Pequeno delay para o usuário ver que o segundo campo foi preenchido
            QTimer.singleShot(100, self.btn_processar.animateClick)




    #def executar_acao_final(self):
        #val1 = self.input_1.text()
        #val2 = self.input_2.text()
        
        #if not val1 or not val2:
         #   self.label_info.setText("⚠️ Erro: Ambos os campos são obrigatórios!")
            #self.statusBar().showMessage("⚠️ Erro: Ambos os campos são obrigatórios!")
         #   return

        # Lógica de processamento aqui
        #print(f"Ação executada para: {val1} e {val2}")
        
        # Reset para o próximo ciclo
        #self.input_1.clear()
        #self.input_2.clear()
        #self.input_1.setFocus()
        #self.label_info.setText("Concluído! Pronto para nova leitura.")
        #self.statusBar().showMessage("Concluído! Pronto para nova leitura.", 5000)
    
    def makeMsgBox(self,text):
        msgBox =  QMessageBox(self)
        msgBox.setText(text)
        msgBox.setIcon(msgBox.Icon.Information)
        msgBox.setStandardButtons(
            msgBox.StandardButton.Ok
        )
        msgBox.exec()


    def _makeSlot(self,func,line1,line2):
        @Slot()
        def realSlot():
            text1 = line1.text()
            text2 = line2.text()
            if not text1 or not text2:
                self.label_info.setText("⚠️ Erro: Ambos os campos são obrigatórios!")
                #self.statusBar().showMessage("⚠️ Erro: Ambos os campos são obrigatórios!")
                return
            # Lógica de processamento aqui
            print(f"Ação executada para: {text1} e {text2}")
            
            # Reset para o próximo ciclo
            self.input_1.clear()
            self.input_2.clear()
            self.input_1.setFocus()
            self.label_info.setText("Concluído! Pronto para nova leitura.")
            if not func(text1,text2):
                self.makeMsgBox("ERRO AO IMPRIMIR! VERIFIQUE O PALET DIGITADO.")
                return
            self.makeMsgBox("ENVIADO PARA IMPRESSORA COM SUCESSO!")

        return realSlot

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ScannerWindow()
    window.show()
    sys.exit(app.exec())