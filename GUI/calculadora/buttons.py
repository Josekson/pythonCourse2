from PySide6.QtWidgets import QPushButton, QGridLayout
from PySide6.QtCore import Slot
from variables import MEDIUM_FONT_SIZE
from utils import isNumOrDot, isEmpity, isValidNumber
import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from display import Display
    from info import Info
    from main_window import MyWindow

class Button(QPushButton):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.configStyle()


    def configStyle(self):
        font = self.font()
        font.setPixelSize(MEDIUM_FONT_SIZE)
        self.setFont(font)
        self.setMinimumSize(75,75)
        #self.setProperty('cssClass','specialButton')

class ButtonGrid(QGridLayout):
    def __init__(
            self,display:'Display',info:'Info', window:'MyWindow',parent=None, 
            ):
        super().__init__(parent)

        self._gridMask = [
            ['C', 'D', '^', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['',  '0', '.', '='],
        ]
        

        self.display = display
        self.info = info
        self.window = window
        self._equation = ''
        self._left = None
        self._right = None
        self._op = None
        self._equationInitialValue = "Sua conta"
        self.equation = self._equationInitialValue
        self._makeGrid()

    @property
    def equation(self):
        return self._equation
    
    @equation.setter
    def equation(self,value): 
        self._equation = value
        self.info.setText(value)


    def executeMath(self):
        print('Sinal recebido por "vouApagarVoce" em',type(self).__name__)
    def clearAll(self):
        print('Sinal recebido por "vouApagarVoce" em',type(self).__name__)
    def doMask(self,*args):
        print(f'Sinal recebido por em',type(self).__name__,args)


    def _makeGrid(self):
        self.display.eqRequested.connect(self._eq)
        self.display.delRequested.connect(self.display.backspace)
        self.display.clearRequested.connect(self._clear)
        self.display.inputPressed.connect(self._insert2Display)
        self.display.operatorPressed.connect(self._operatorClicked)
        # AGORA TODAS ESSAS FUNCOES SAO SLOTs


        for row,rowValue in enumerate(self._gridMask):
            for column,columnValue  in enumerate(rowValue):
                #print(row,column)
                button = Button(columnValue)
                if not isNumOrDot(columnValue) and not isEmpity(columnValue):
                    button.setProperty('cssClass','specialButton')
                    self._configSpecialButton(button)
                    
                else:
                    slot = self._makeSlot(self._insert2Display, columnValue)
                    self._click(button,slot)
                self.addWidget(button,row,column)
                
    
    def _click(self, button:Button, slot):
        button.clicked.connect(slot)
        
    
    def _configSpecialButton(self,button:Button):
        text = button.text()
        if text == "C":
            #slot = self._makeSlot(self.display.clear)
            self._click(button,self._clear)
            #button.clicked.connect(self._clear) # JEITO MAIS FÁCIL

        if text in "+-/*^":
            #slot = self._makeSlot(self.display.clear)
            self._click(
                button,self._makeSlot(self._operatorClicked, text)
                )
            
            #button.clicked.connect(self._clear) # JEITO MAIS FÁCIL

        if text == "=":
            #slot = self._makeSlot(self.display.clear)
            self._click(
                button,self._eq
                )
            
        if text == "D":
            #slot = self._makeSlot(self.display.clear)
            self._click(
                button,self.display.backspace
                )
        self.display.setFocus()
            #button.clicked.connect(self._clear) # JEITO MAIS FÁCIL


    def _makeSlot(self,func,*args,**kwargs):
        @Slot()
        def realSlot():
            func(*args,**kwargs)
        return realSlot

    @Slot()
    def _insert2Display(self,text):
        newDisplayValue = self.display.text() + text
        if not isValidNumber(newDisplayValue):
            self._showError("NÃO DIGITOU NADA 2!")
            return
        self.display.insert(text)
        self.display.setFocus()
    
    @Slot()
    def _clear(self):
        self._left = None
        self._right = None
        self._op = None
        self.display.clear()
        self.equation = self._equationInitialValue
    
    @Slot()
    def _operatorClicked(self,text):
        #buttonText = button.text() # +-/*
        displayText = self.display.text() # Número left
        self.display.clear()

        if not isValidNumber(displayText) and self._left is None:
            self._showError("NÃO DIGITOU NADA!")
            return
        
        if self._left is None:
            self._left = float(displayText)

        
        self._op = text
        self.equation = f'{self._left} {self._op} ??'
        
        #print(buttonText)
    
    @Slot()
    def _eq(self):
        displayText = self.display.text()
        if not isValidNumber(displayText) and self._right is None:
            self._showError("Você não digitou o outro número da conta!")
            return
        
        if self._right is None:
            self._right = float(displayText)
            self._rightStr = str(self._right)

        info = self.info.text()
        #if "^" in info:
        #    info = info.replace("^","**")

        
        self._op = info.replace('??',self._rightStr)
        
        result: float | str = 'ERROR!'
        try:
            if "^" in self._op:
                result = math.pow(self._left,self._right)
                #result = eval(self._op.replace("^","**"))    
            else:
                result = eval(self._op)
            
        except ZeroDivisionError:
            self._showError('Zero Division Error')
            
        
        except OverflowError:
            self._showError('Número muito grande!')
            
    
        finally:
            
            #if "**" in self._op:
            #    self._op = self._op.replace("**","^")
            self.info.setText(f'{self._op} = {result}')
            self.display.clear()
            self._left = result
            self._right = None
            self._op = None

            if result == 'ERROR!':
                self._left = None
    

    def _showError(self, text):
        msgBox = self.window.makeMsgBox()
        msgBox.setInformativeText('''
Em informática, wiki ([ˈwiki], do havaiano "super veloz") é um sistema de gestão de conteúdo e também uma linguagem de marcação utilizada em websites que contém hipertexto e hiperligações que trabalham com o software wiki, no qual vários usuários modificam/editam colaborativamente ao mesmo tempo o seu conteúdo e/ou a estrutura do wiki diretamente usando um navegador web, com a ajuda de um editor de texto enriquecido.[1]        
''')
        
        msgBox.setText(text)
        msgBox.setIcon(msgBox.Icon.Critical)
        msgBox.setStandardButtons(
            msgBox.StandardButton.Ok |
            msgBox.StandardButton.Cancel |
            msgBox.StandardButton.Save
        )

        msgBox.button(msgBox.StandardButton.Ok).setText("SIM!") # MUDAR TEXTO DO BOTÃO
        msgBox.button(msgBox.StandardButton.Cancel).setText("CANCELAR!") # MUDAR TEXTO DO BOTÃO
        msgBox.button(msgBox.StandardButton.Save).setText("SALVAR!") # MUDAR TEXTO DO BOTÃO
        
        result = msgBox.exec()

        # ABAIXO MOSTRA COMO PEGAR EM QUAL BOTAO O USUARIO CLICOU!
        if result == msgBox.StandardButton.Ok:
            print("USUÁRIO CLICOU EM OK")
        elif result == msgBox.StandardButton.Cancel:
            print("USUÁRIO CLICOU EM CANCEL")
        elif result == msgBox.StandardButton.Save:
            print("USUÁRIO CLICOU EM SAVE")
    

    def _showInfo(self, text):
        msgBox = self.window.makeMsgBox()
        msgBox.setInformativeText('''
Em informática, wiki ([ˈwiki], do havaiano "super veloz") é um sistema de gestão de conteúdo e também uma linguagem de marcação utilizada em websites que contém hipertexto e hiperligações que trabalham com o software wiki, no qual vários usuários modificam/editam colaborativamente ao mesmo tempo o seu conteúdo e/ou a estrutura do wiki diretamente usando um navegador web, com a ajuda de um editor de texto enriquecido.[1]        
''')
        
        msgBox.setText(text)
        msgBox.setIcon(msgBox.Icon.Information)
        msgBox.setStandardButtons(
            msgBox.StandardButton.Ok |
            msgBox.StandardButton.Cancel |
            msgBox.StandardButton.Save
        )

        msgBox.button(msgBox.StandardButton.Ok).setText("SIM!") # MUDAR TEXTO DO BOTÃO
        msgBox.button(msgBox.StandardButton.Cancel).setText("CANCELAR!") # MUDAR TEXTO DO BOTÃO
        msgBox.button(msgBox.StandardButton.Save).setText("SALVAR!") # MUDAR TEXTO DO BOTÃO
        

        result = msgBox.exec()

        # ABAIXO MOSTRA COMO PEGAR EM QUAL BOTAO O USUARIO CLICOU!
        if result == msgBox.StandardButton.Ok:
            print("USUÁRIO CLICOU EM OK")
        elif result == msgBox.StandardButton.Cancel:
            print("USUÁRIO CLICOU EM CANCEL")
        elif result == msgBox.StandardButton.Save:
            print("USUÁRIO CLICOU EM SAVE")
