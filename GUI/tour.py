import sys
from PySide6.QtWidgets import (QApplication, 
                               QWidget, 
                               QVBoxLayout, 
                               QLineEdit, 
                               QPushButton, 
                               QLabel)

class MinhaJanela(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Captura de Texto")
        self.resize(300, 150)

        # 1. Criando os elementos (widgets)
        self.layout = QVBoxLayout()
        
        self.input_texto = QLineEdit()
        self.input_texto.setPlaceholderText("Digite algo aqui...")
        
        self.botao = QPushButton("Executar Ação")
        self.label_status = QLabel("Aguardando entrada...")

        # 2. Adicionando ao layout
        self.layout.addWidget(self.input_texto)
        self.layout.addWidget(self.botao)
        self.layout.addWidget(self.label_status)
        self.setLayout(self.layout)

        # 3. Conectando o clique do botão à função
        self.botao.clicked.connect(self.processar_clique)

    def processar_clique(self):
        # Pega o valor digitado
        conteudo = self.input_texto.text()

        if conteudo.strip():
            # Aqui você gera a sua ação
            print(f"Ação gerada para: {conteudo}")
            self.label_status.setText(f"Última ação: {conteudo}")
            
            # O "pulo do gato": limpa o campo após pegar o valor
            self.input_texto.clear()
        else:
            self.label_status.setText("Digite algo antes de clicar!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = MinhaJanela()
    janela.show()
    sys.exit(app.exec())