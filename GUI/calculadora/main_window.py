from PySide6.QtWidgets import (
    QMainWindow,
    QVBoxLayout,
    QWidget,
    QMessageBox
    )


class MyWindow(QMainWindow):
    def __init__(self,parent = None ):
        super().__init__(parent)

        # Configurando o layout básico:
        self.cw = QWidget()
        self.vlayout = QVBoxLayout()

        self.setCentralWidget(self.cw)
        self.cw.setLayout(self.vlayout)

    
        # Título da janela
        self.setWindowTitle("Calculadora")


        # Define o ícone


        # Última coisa a ser feita:
    def adjustFixedSize(self):
        self.adjustSize() # Ao final da montagem da tela, use esta funçao para a tela se ajustar ao tamanho
        self.setFixedSize(self.width(),self.height()) #Definir tamanho fixo da tela do tamanho que ela abrir
        
    def addWidgets2VLayout(self,widget):
        self.vlayout.addWidget(widget)
    
    def makeMsgBox(self):
        return QMessageBox(self)