import sys
import time
import requests
from PySide6.QtWidgets import (QApplication, QMainWindow, QPlainTextEdit, 
                             QVBoxLayout, QWidget, QPushButton, QLabel, 
                             QLineEdit, QDialog, QMessageBox)
from PySide6.QtCore import QThread, Signal, Slot, Qt

# --- TRABALHADOR EM SEGUNDO PLANO (WORKER) ---
class AutomationWorker(QThread):
    log_signal = Signal(str)
    finished_signal = Signal()

    def run(self):
        passos = [
            "Checando sensores...",
            "Validando firmware...",
            "Leitura de QR Code: OK",
            "PASS"
        ]

        for p in passos:
            time.sleep(1.2)
            self.log_signal.emit(p)
        
        self.finished_signal.emit()

# --- TELA DE LOGIN (OTIMIZADA PARA SCANNER) ---
class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Autenticação via Scanner")
        self.setFixedSize(350, 220)
        
        # Armazenará os dados retornados pela API
        self.user_data = None 
        
        layout = QVBoxLayout()
        
        self.label_info = QLabel("Aguardando leitura do LOGIN...")
        self.label_info.setStyleSheet("font-weight: bold; color: #0056b3; font-size: 14px;")
        self.label_info.setAlignment(Qt.AlignCenter)
        
        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Escaneie o QR Code de Login")
        self.input_user.setFixedHeight(35)
        
        self.input_pass = QLineEdit()
        self.input_pass.setEchoMode(QLineEdit.Password)
        self.input_pass.setPlaceholderText("Escaneie o QR Code de Senha")
        self.input_pass.setFixedHeight(35)
        
        layout.addWidget(self.label_info)
        layout.addSpacing(10)
        layout.addWidget(QLabel("Usuário:"))
        layout.addWidget(self.input_user)
        layout.addWidget(QLabel("Senha:"))
        layout.addWidget(self.input_pass)
        
        self.setLayout(layout)
        self.input_user.setFocus()

    def keyPressEvent(self, event):
        # Captura o Enter enviado pelo Scanner
        if event.key() in (Qt.Key_Return, Qt.Key_Enter):
            if self.input_user.hasFocus():
                if self.input_user.text().strip():
                    self.input_pass.setFocus()
                    self.label_info.setText("LOGIN OK! Agora a SENHA...")
                    self.label_info.setStyleSheet("font-weight: bold; color: #28a745;")
            
            elif self.input_pass.hasFocus():
                if self.input_pass.text().strip():
                    self.handle_login()
        else:
            super().keyPressEvent(event)

    def handle_login(self):
        user = self.input_user.text().strip()
        pw = self.input_pass.text().strip()

        # --- EXEMPLO DE LÓGICA DE API ---
        # Aqui você substituiria pela sua URL e lógica real
        try:
            # Exemplo simulado de sucesso:
            if user == "admin" and pw == "123":
                self.user_data = {"nome": "Operador Padrão", "token": "TOKEN_API_123"}
                self.accept()
            else:
                QMessageBox.warning(self, "Erro de Acesso", "Usuário ou Senha inválidos!")
                self.reset_fields()
        except Exception as e:
            QMessageBox.critical(self, "Erro de Conexão", f"Falha na API: {str(e)}")
            self.reset_fields()

    def reset_fields(self):
        self.input_user.clear()
        self.input_pass.clear()
        self.input_user.setFocus()
        self.label_info.setText("Aguardando leitura do LOGIN...")
        self.label_info.setStyleSheet("font-weight: bold; color: #0056b3;")

# --- TELA PRINCIPAL ---
class SmartConsole(QMainWindow):
    def __init__(self, login_info):
        super().__init__()
        self.user_info = login_info
        self.setWindowTitle(f"Monitor de Teste - Logado como: {self.user_info['nome']}")
        self.resize(600, 450)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)

        self.console = QPlainTextEdit()
        self.console.setReadOnly(True)
        self.set_console_style("default")
        self.layout.addWidget(self.console)

        self.btn_start = QPushButton("INICIAR TESTE")
        self.btn_start.setFixedHeight(50)
        self.btn_start.setStyleSheet("font-weight: bold; font-size: 14px;")
        self.btn_start.clicked.connect(self.start_test)
        self.layout.addWidget(self.btn_start)

        self.worker = AutomationWorker()
        self.worker.log_signal.connect(self.process_log)
        self.worker.finished_signal.connect(self.on_finished)

    def set_console_style(self, mode):
        if mode == "success":
            self.console.setStyleSheet("""
                background-color: #28a745; color: white; 
                font-family: 'Consolas'; font-weight: bold; font-size: 14px;
            """)
        else:
            self.console.setStyleSheet("""
                background-color: #2b2b2b; color: #cfcfcf; 
                font-family: 'Consolas'; font-size: 13px;
            """)

    @Slot(str)
    def process_log(self, text):
        self.console.appendPlainText(f"> {text}")
        if text == "PASS":
            self.set_console_style("success")
        self.console.ensureCursorVisible()

    def start_test(self):
        self.console.clear()
        self.console.appendPlainText(f"Sessão: {self.user_info['token']}")
        self.set_console_style("default")
        self.btn_start.setEnabled(False)
        self.worker.start()

    @Slot()
    def on_finished(self):
        self.btn_start.setEnabled(True)

# --- EXECUÇÃO DO PROGRAMA ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Passo 1: Abrir Login
    login_dialog = LoginWindow()
    
    if login_dialog.exec() == QDialog.Accepted:
        # Passo 2: Se logar, abre a principal passando os dados da API
        main_app = SmartConsole(login_dialog.user_data)
        main_app.show()
        sys.exit(app.exec())
    else:
        # Se fechar o login, encerra tudo
        sys.exit(0)