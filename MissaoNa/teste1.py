import sys
import time
from pathlib import Path

import requests
from PySide6.QtCore import Qt, QTimer, QThread, Signal, QRect
from PySide6.QtGui import QPixmap, QFont
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QHBoxLayout
)

# =========================
# CONFIG (AJUSTE AQUI)
# =========================
WATCH_DIR = r"C:\temp\aoi_inbox"       # pasta monitorada
POLL_MS = 250                         # intervalo de verificação
MIN_AGE_SECONDS = 0.8                 # evita pegar arquivo enquanto copia

API_URL = "http://127.0.0.1:8000/process"  # sua API
REQUEST_TIMEOUT = 30
VERIFY_SSL = False
# =========================


def clear_directory(dir_path: str):
    """Apaga tudo ao iniciar."""
    p = Path(dir_path)
    p.mkdir(parents=True, exist_ok=True)
    for f in p.iterdir():
        if f.is_file():
            try:
                f.unlink()
            except Exception as e:
                print(f"⚠️ Não consegui apagar {f.name}: {e}")


def find_ready_jpg(dir_path: str):
    """
    Pega o primeiro JPG/JPEG que já "parou de ser escrito"
    (mtime antigo o suficiente).
    """
    p = Path(dir_path)
    if not p.exists():
        p.mkdir(parents=True, exist_ok=True)
        return None

    files = sorted(
        [f for f in p.iterdir() if f.is_file() and f.suffix.lower() in [".jpg", ".jpeg"]],
        key=lambda x: x.stat().st_mtime
    )
    if not files:
        return None

    candidate = files[0]
    age = time.time() - candidate.stat().st_mtime
    if age >= MIN_AGE_SECONDS:
        return candidate
    return None


# =========================
# THREAD: REQUEST
# =========================
class RequestWorker(QThread):
    finished = Signal(int, object, str)  # status_code, json_or_none, error_msg

    def __init__(self, serial: str, image_path: str):
        super().__init__()
        self.serial = serial
        self.image_path = image_path

    def run(self):
        try:
            # Ajuste conforme sua API
            payload = {"serial": self.serial}

            # Se sua API precisar da imagem também, use isso:
            # with open(self.image_path, "rb") as f:
            #     files = {"file": f}
            #     resp = requests.post(API_URL, data=payload, files=files,
            #                          timeout=REQUEST_TIMEOUT, verify=VERIFY_SSL)

            resp = requests.post(
                API_URL,
                json=payload,
                timeout=REQUEST_TIMEOUT,
                verify=VERIFY_SSL
            )

            status = resp.status_code
            try:
                js = resp.json()
            except Exception:
                js = None

            self.finished.emit(status, js, "")
        except Exception as e:
            self.finished.emit(-1, None, str(e))


# =========================
# FULLSCREEN IMAGE (modo "Photos" = cover + crop)
# =========================
class FullscreenImageWindow(QWidget):
    def __init__(self, image_path: str):
        super().__init__()

        # sem borda e tela cheia real
        self.setWindowFlag(Qt.FramelessWindowHint, True)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.label = QLabel()
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("background-color: black;")
        layout.addWidget(self.label)

        # cria atributo antes de qualquer resize/event
        self.pixmap_original = QPixmap(str(image_path))

        # abre fullscreen
        self.showFullScreen()

        # aplica scale depois que a janela realmente existe
        QTimer.singleShot(0, self._apply_scaled_pixmap)

    def _apply_scaled_pixmap(self):
        if self.pixmap_original.isNull():
            self.label.setText("Erro ao carregar a imagem.")
            return

        # pega a tela atual (mais confiável em fullscreen)
        screen = self.windowHandle().screen() if self.windowHandle() else self.screen()
        geo = screen.geometry()
        target_w, target_h = geo.width(), geo.height()

        # 1) escala expandindo (preenche a tela mantendo proporção)
        scaled = self.pixmap_original.scaled(
            target_w,
            target_h,
            Qt.KeepAspectRatioByExpanding,
            Qt.SmoothTransformation
        )

        # 2) recorta o centro para ficar exatamente do tamanho da tela
        x = max(0, (scaled.width() - target_w) // 2)
        y = max(0, (scaled.height() - target_h) // 2)
        cropped = scaled.copy(QRect(x, y, target_w, target_h))

        self.label.setPixmap(cropped)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        # evita correr antes de tudo estar pronto
        if not hasattr(self, "pixmap_original") or self.pixmap_original.isNull():
            return
        self._apply_scaled_pixmap()

    def keyPressEvent(self, event):
        # bloqueia ESC para o operador não fechar na mão
        if event.key() == Qt.Key_Escape:
            event.ignore()
        else:
            super().keyPressEvent(event)


# =========================
# RESULT: PASS / FAIL
# =========================
class ResultWindow(QWidget):
    def __init__(self, ok: bool):
        super().__init__()
        self.setWindowFlag(Qt.FramelessWindowHint, True)
        self.showFullScreen()

        bg = "#00A000" if ok else "#B00000"
        txt = "PASS" if ok else "FAIL"

        self.setStyleSheet(f"background-color: {bg};")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        label = QLabel(txt)
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("color: white;")

        font = QFont()
        font.setPointSize(120)
        font.setBold(True)
        label.setFont(font)

        layout.addWidget(label)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            event.ignore()
        else:
            super().keyPressEvent(event)


# =========================
# SERIAL + START
# =========================
class SerialWindow(QWidget):
    started = Signal(str)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Serial da Placa")
        self.setFixedSize(520, 220)

        root = QVBoxLayout(self)

        title = QLabel("Escaneie/Digite o SERIAL da placa")
        title.setAlignment(Qt.AlignCenter)
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title.setFont(title_font)
        root.addWidget(title)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Serial (QR Code)")
        self.input.setFont(QFont("Arial", 16))
        self.input.setFocus()
        root.addWidget(self.input)

        row = QHBoxLayout()
        self.btn = QPushButton("START")
        self.btn.setFont(QFont("Arial", 14, QFont.Bold))
        self.btn.setMinimumHeight(50)
        row.addStretch(1)
        row.addWidget(self.btn)
        row.addStretch(1)
        root.addLayout(row)

        self.btn.clicked.connect(self._on_start)
        self.input.returnPressed.connect(self._on_start)

    def _on_start(self):
        serial = self.input.text().strip()
        if not serial:
            self.input.setPlaceholderText("Serial obrigatório!")
            return
        self.started.emit(serial)


# =========================
# CONTROLLER
# =========================
class AppController:
    def __init__(self):
        self.processing = False
        self.current_file: Path | None = None

        self.serial_window: SerialWindow | None = None
        self.image_window: FullscreenImageWindow | None = None
        self.result_window: ResultWindow | None = None
        self.worker: RequestWorker | None = None

        self.timer = QTimer()
        self.timer.timeout.connect(self.poll_folder)

    def start(self):
        clear_directory(WATCH_DIR)
        self.timer.start(POLL_MS)
        print("✅ Rodando e vigiando:", WATCH_DIR)

    def poll_folder(self):
        if self.processing:
            return

        file_path = find_ready_jpg(WATCH_DIR)
        if file_path is None:
            return

        self.processing = True
        self.current_file = file_path
        print("📥 Novo arquivo:", file_path.name)

        self.serial_window = SerialWindow()
        self.serial_window.started.connect(self.on_serial_started)
        self.serial_window.show()
        self.serial_window.raise_()
        self.serial_window.activateWindow()

    def on_serial_started(self, serial: str):
        # fecha janela do serial
        if self.serial_window:
            self.serial_window.close()
            self.serial_window = None

        # abre imagem fullscreen (modo Photos)
        self.image_window = FullscreenImageWindow(str(self.current_file))

        # request em paralelo (imagem continua aberta)
        self.worker = RequestWorker(serial, str(self.current_file))
        self.worker.finished.connect(self.on_request_finished)
        self.worker.start()

    def on_request_finished(self, status_code: int, js: object, error_msg: str):
        # fecha imagem quando terminar a request
        if self.image_window:
            self.image_window.close()
            self.image_window = None

        if status_code == -1:
            print(f"❌ Erro na request: {error_msg}")
            ok = False
        else:
            print(f"📡 status_code={status_code} json={js}")
            # regra: status=200 e json()==2 => PASS
            ok = (status_code == 200 and js == 2)

        # mostra PASS/FAIL por 2s
        self.result_window = ResultWindow(ok)
        QTimer.singleShot(2000, self.finish_cycle)

    def finish_cycle(self):
        if self.result_window:
            self.result_window.close()
            self.result_window = None

        # apaga arquivo processado
        if self.current_file and self.current_file.exists():
            try:
                self.current_file.unlink()
                print("🗑️ Apagado:", self.current_file.name)
            except Exception as e:
                print(f"⚠️ Não consegui apagar {self.current_file.name}: {e}")

        self.current_file = None
        self.processing = False
        print("🔁 Aguardando próximo arquivo...")


def main():
    app = QApplication(sys.argv)
    controller = AppController()
    controller.start()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
