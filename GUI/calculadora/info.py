from PySide6.QtWidgets import (
    QLabel)
from PySide6.QtCore import Qt


class Info(QLabel):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

    
    def setStyle_(self,len):
        self.setStyleSheet(f'font-size:{len}px')
        self.setAlignment(Qt.AlignmentFlag.AlignRight)
