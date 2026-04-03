import sys
import time

from PySide6.QtCore import (QObject, # O QObject NÃO É UMA TELA, MAS ELE CONSEGUE SE COMUNICAR COM A TELA DO PYSIDE6
                            Signal,Slot, QThread) 
from PySide6.QtWidgets import QWidget, QApplication
from workerUi import Ui_MyWidget


class Worker1(QObject):
    started = Signal(str)
    progressed = Signal(str)
    finished = Signal(str)


    def run(self):
        value = '0'
        self.started.emit(value)
        for i in range(5):
            value = str(i)
            self.progressed.emit(value)
            time.sleep(i)
        self.finished.emit(value)



class MyMainWidget(QWidget,Ui_MyWidget):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setupUi(self)

        # O PROBLEMA DE TER 2 BOTÕES É QUE QUANDO UM É ATIVADO, A APLICAÇÃO TODA DA TELA É TRAVADA!
        self.button1.clicked.connect(self.hardWork1)
        self.button2.clicked.connect(self.hardWork2)
    
    # O PROBLEMA DE TER 2 BOTÕES É QUE QUANDO UM É ATIVADO, A APLICAÇÃO TODA DA TELA É TRAVADA!
    def hardWork1(self):
        worker = Worker1()
        thread = QThread()

        # Mover o worker para a Thread 
        worker.moveToThread(thread)

        # Run
        thread.started.connect(worker.run)

        worker.finished.connect(thread.quit)

    def hardWork2(self):
        for i in range(5):
            print(i)
            time.sleep(i)
        self.label2.setText(' 2 finalizado!')
    # O PROBLEMA DE TER 2 BOTÕES É QUE QUANDO UM É ATIVADO, A APLICAÇÃO TODA DA TELA É TRAVADA!

if __name__=="__main__":
    app = QApplication(sys.argv)
    centralWidget = MyMainWidget()
    centralWidget.show()
    app.exec()