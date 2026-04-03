from typing import cast # O CAST SERVE PARA TROCAR O TIPO

from PySide6.QtWidgets import QMainWindow, QApplication, QLineEdit
from window import Ui_MainWindow
from PySide6.QtCore import Slot, QEvent,QObject,Qt
from PySide6.QtGui import QKeyEvent



class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setupUi(self) # SEMPRE EXECUTAR ESTE MÉTODO

        self.buttonSend.clicked.connect(self._makeSlot(self._action,self.lineName))
        self.lineName.setStyleSheet('background: red')

        #PEGAR TECLAS DO TECLADO:
        #self.lineName.returnPressed.connect() JEITO 1
        self.lineName.installEventFilter(self)

    #PEGAR TECLAS DO TECLADO:
    def eventFilter(self, watched, event:QEvent):
        
        if event.type() == QEvent.Type.KeyPress: #TENHO CERTEZA QUE SE ENTRAR NO IF, SERA DO TIPO KEYPRESS
            # TROCAR O EVENTO:
            #                 tipo, variavel que deseja mudar o tipo
            event = cast(QKeyEvent, event)
            text = event.text()
            keys = event.key()
            KEYS = Qt.Key
            isEnter = keys in [KEYS.Key_Enter, KEYS.Key_Return]
            
            if isEnter:
                print("EU CLIQUEI NO ENTER")


        return super().eventFilter(watched, event)


    def _makeSlot(self,func,text:QLineEdit):
        
        @Slot()
        def realSlot():
            texto = text.text()
            return func(texto)
        return realSlot

    def _action(self,text):
        self.labelResult.setText(text)


if __name__=="__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()