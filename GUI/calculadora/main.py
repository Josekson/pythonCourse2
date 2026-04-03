from PySide6.QtWidgets import (
    QApplication,
    QLineEdit, # é o INPUT para textos menores (INPUT com uma linha)
    QTextEdit # é o INPUT, só que para textos maiores (INPUT com várias linhas)
)


from info import Info
from display import Display
from variables import *
from PySide6.QtGui import QIcon
from main_window import MyWindow
import sys 
from styles import setupTheme
from buttons import Button, ButtonGrid 
import os


if __name__=='__main__':
    #user = os.getlogin().strip()Ä
    app = QApplication(sys.argv)
    setupTheme(app)
    window = MyWindow()
    

    info = Info()
    info.setStyle_(SMALL_FONT_SIZE)

    #infoUser = Info(f'Usuário: {user}')
    #infoUser.setStyle_(BIG_FONT_SIZE)

    display = Display()
    #display.setPlaceholderText('Aguardando número: ') # Texto congelado na tela
    display.setStyle(SMALL_FONT_SIZE)


    buttonsGrid = ButtonGrid(display,info,window)

    # Window.vlayout.addWidget(label)
    window.addWidgets2VLayout(info)
    #window.addWidgets2VLayout(infoUser)
    window.addWidgets2VLayout(display)

    window.vlayout.addLayout(buttonsGrid)


    # Definir o ícone
    icone = QIcon(str(CAMINHO_ICON))
    window.setWindowIcon(icone)
    app.setWindowIcon(icone)


    status_bar = window.statusBar()
    status_bar.showMessage('Created by: Josekson Gonçalves da Silva')


    #Executa tudo
    window.adjustFixedSize() # Sempre por último
    window.show()
    app.exec()
    #sys.exit(app.exec())