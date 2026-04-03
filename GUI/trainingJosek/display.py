from PySide6.QtWidgets import QLineEdit
from PySide6.QtCore import Qt # USAR PARA O ALIGNMENT

class Display(QLineEdit):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

    
    def setStyle(self,len):
        self.setStyleSheet(f'font-size:{len}px')
        #self.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.setTextMargins(15,15,15,15) # COLOCA UM ESPAÇO ENTRE O CURSOR E A TELA
    
    def SetPwdStyle(self):
        self.setEchoMode(QLineEdit.EchoMode.Password)