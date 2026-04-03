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
    #user = os.getlogin().strip()
    app = QApplication(sys.argv)
    setupTheme(app)
    window = MyWindow()
    

    info = Info('Login - JEMSTS ')
    info.setStyle_(BIG_FONT_SIZE)

    #infoUser = Info(f'Usuário: {user}')
    #infoUser.setStyle_(BIG_FONT_SIZE)

    displayUser = Display()
    displayUser.setPlaceholderText('Matrícula: ') # Texto congelado na tela
    displayUser.setStyle(SMALL_FONT_SIZE)


    
    displayPwd = Display()
    displayPwd.setPlaceholderText('Senha: ') # Texto congelado na tela
    displayPwd.setStyle(SMALL_FONT_SIZE)
    displayPwd.SetPwdStyle()

    button = Button('LogIn') 

    # Window.vlayout.addWidget(label)
    window.add_Widgets(info)
    #window.add_Widgets(infoUser)
    window.add_Widgets(displayUser)
    window.add_Widgets(displayPwd)
    window.add_Widgets(button)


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