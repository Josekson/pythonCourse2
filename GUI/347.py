# ->QApplication (app)
#    -> QMainWindow(Window -> Set central Widget)
    #   ->CentralWidget (central_widget)
    #    ->Layout (layout)
    #     ->Widget 1,etc
    #   ->Show
# ->Exec


from PySide6.QtCore import Slot
from PySide6.QtWidgets import (QApplication, QGridLayout, QWidget,
                               QPushButton, QMainWindow)

import sys

# SLOT ABAIXO
# SEMPRE DECORE SEUS SLOTS (SUAS FUNÇOES)


@Slot()
def imprimir(checked):
    print('marcado como',checked)


@Slot()
def terceiro_slot(action):
    def inner():
        imprimir(action.isChecked())
    return inner


# SLOT ACIMA
app = QApplication(sys.argv)

window = QMainWindow()
widget = QWidget()

window.setCentralWidget(widget)
window.setWindowTitle('Filtro Router')
layout = QGridLayout()

widget.setLayout(layout)

button1 = QPushButton('TEXTO 1')
button1.setStyleSheet('font-size:80px')


button2 = QPushButton('TEXTO 2')
button2.setStyleSheet('font-size:40px')


button3 = QPushButton('TEXTO 3')
button3.setStyleSheet('font-size:40px')

button1.clicked.connect(terceiro_slot(button2)) # Para botao nos temos clicked e dentro do clicked é passado apenas a função sem parenteses e sem argumentos, pois o botao ja envia um valor
# dentro do connect vai uma função sem parenteses e sem argumentos, esta funçao é chamda de slot
# Toda e qualquer funçao dentro do connect sao slots 

layout.addWidget(button1,1,1,1,2)
layout.addWidget(button2,2,1)
layout.addWidget(button3,2,2)


status_bar = window.statusBar()
status_bar.showMessage('Created by: Josekson Gonçalves da Silva')

window.show()
app.exec()