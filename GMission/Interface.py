import sys
from OfficialAnalyzer import *
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLineEdit, QLabel, QFileDialog,
                             QMessageBox)

from PySide6.QtCore import Qt,Slot



class InterfaceComparador(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Comparador de Forecast NSRM")
        self.setMinimumWidth(800) # Janela um pouco mais larga para caber caminhos longos
        self.statusBar().showMessage('Created by: Josekson Gonçalves da Silva')
        # Widget Central
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout_principal = QVBoxLayout(self.central_widget)
        self.layout_principal.setContentsMargins(20, 20, 20, 20)

        # --- ARQUIVO ANTIGO (W07) ---
        self.layout_principal.addWidget(QLabel("Caminho do Arquivo 1:"))
        self.layout_old = QHBoxLayout()
        self.input_old = QLineEdit()
        self.input_old.setPlaceholderText("Selecione o arquivo 1...")
        
        self.btn_browse_old = QPushButton("Procurar")
        self.btn_browse_old.clicked.connect(lambda: self.selecionar_arquivo(self.input_old))
        
        self.layout_old.addWidget(self.input_old)
        self.layout_old.addWidget(self.btn_browse_old)
        self.layout_principal.addLayout(self.layout_old)

        self.layout_principal.addSpacing(10)

        # --- ARQUIVO NOVO (W08) ---
        self.layout_principal.addWidget(QLabel("Caminho do Arquivo 2:"))
        self.layout_new = QHBoxLayout()
        self.input_new = QLineEdit()
        self.input_new.setPlaceholderText("Selecione o arquivo 2...")
        
        self.btn_browse_new = QPushButton("Procurar")
        self.btn_browse_new.clicked.connect(lambda: self.selecionar_arquivo(self.input_new))
        
        self.layout_new.addWidget(self.input_new)
        self.layout_new.addWidget(self.btn_browse_new)
        self.layout_principal.addLayout(self.layout_new)

        # --- BOTÃO DE AÇÃO ---
        self.layout_principal.addSpacing(30)
        self.btn_executar = QPushButton("GERAR COMPARATIVO")
        self.btn_executar.clicked.connect(self._makeSlot(executar_comparacao,self.input_new,self.input_old))
        self.btn_executar.setMinimumHeight(50)
        self.btn_executar.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                font-weight: bold;
                font-size: 14px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
        """)
        self.layout_principal.addWidget(self.btn_executar)

    def selecionar_arquivo(self, campo_texto):
        # O QFileDialog já permite o "duplo clique" nativo do Windows
        arquivo, _ = QFileDialog.getOpenFileName(
            self, 
            "Selecionar Planilha", 
            "", 
            "Arquivos Excel (*.xlsx *.xls)"
        )
        if arquivo:
            campo_texto.setText(arquivo)

    def _makeSlot(self,func,file1,file2):
        @Slot()
        def realSlot():
            fileName1 = file1.text()
            fileName2 = file2.text()
            result = func(fileName1,fileName2)
            if result:
                self.makeMsgBox("PLANILHA CRIADA COM SUCESSO!")
            else:
                self.makeMsgBox("ERRO AO CRIAR PLANILHA!")
        return realSlot


    def makeMsgBox(self,text):
        msgBox =  QMessageBox(self)
        msgBox.setText(text)
        msgBox.setIcon(msgBox.Icon.Information)
        msgBox.setStandardButtons(
            msgBox.StandardButton.Ok
        )
        msgBox.exec()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = InterfaceComparador()
    janela.show()
    sys.exit(app.exec())