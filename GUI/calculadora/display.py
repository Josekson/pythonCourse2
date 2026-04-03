from PySide6.QtWidgets import QLineEdit
from PySide6.QtGui import QKeyEvent
from PySide6.QtCore import Qt, Signal # USAR PARA O ALIGNMENT
from utils import isEmpity, isNumOrDot

class Display(QLineEdit):

    eqRequested = Signal()
    delRequested = Signal()
    clearRequested = Signal()
    inputPressed = Signal(str) # SE QUISER ENVIAR UM VALOR NO SINAL, É NECESSÁRIO DIZER A TIPAGEM
    operatorPressed = Signal(str)

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
    

    def setStyle(self,len):
        self.setStyleSheet(f'font-size:{len}px')
        self.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.setTextMargins(15,15,15,15) # COLOCA UM ESPAÇO ENTRE O CURSOR E A TELA
    

    def SetPwdStyle(self):
        self.setEchoMode(QLineEdit.EchoMode.Password)
    

    def keyPressEvent(self, event:QKeyEvent): # PEGAR VALOR PRESSIONADO NO TECLADO PELO USUÁRIO
        text = event.text().strip() # 
        key = event.key()
        KEYS = Qt.Key

       

        isEnter = key in [KEYS.Key_Enter ,  KEYS.Key_Return ,  KEYS.Key_Equal]
        isDelete = key in [KEYS.Key_Backspace ,  KEYS.Key_Delete ,  KEYS.Key_D]
        isEsc = key in [KEYS.Key_Escape, KEYS.Key_C]
        isOperator = key in [KEYS.Key_Plus, KEYS.Key_Minus ,
                              KEYS.Key_Slash, KEYS.Key_Asterisk,
                              KEYS.Key_P]

        if isEnter:
            
            self.eqRequested.emit() # EMITE UM SINAL 
            return event.ignore()
        
        if isDelete:
            
            self.delRequested.emit()
            return event.ignore()
       
        if isOperator:
            
            if text.lower() == 'p':
                text = '^'
            self.operatorPressed.emit(text)
            return event.ignore()
        
        if isEsc:
            
            self.clearRequested.emit()
            
            return event.ignore() # DESSA FORMA VOCE IGNORA O VALOR DO TECLADO 
        #return super().keyPressEvent(event) # SE O RETURN NAO FOR USADO, AS TECLAS DO TECLADO SERÃO BLOQUEADAS


        # NÃO PASSAR DAQUI SE NÃO TIVER TEXTO
        if isEmpity(text):
            return event.ignore()
        

        if isNumOrDot(text):
           
            self.inputPressed.emit(text) # EMITIR O TEXTO COLOCANDO O SINAL
            return event.ignore()