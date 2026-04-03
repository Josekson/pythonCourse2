import subprocess
import time
import logging
import sys
import ctypes

# Configuração de Log
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def is_admin():
    """Verifica se o script está rodando como administrador."""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

class MouseController:
    """
    Controlador de Mouse robusto para Automação Industrial.
    """
    def __init__(self, target_id="HID\\VID_046D&PID_C534"):
        # Usamos o ID específico que você encontrou para evitar erro de ambiguidade
        self.target_id = target_id

    def _run_ps_command(self, action: str):
        """Executa comando PowerShell seguro."""
        # Filtra pelo ID exato e garante que é um mouse
        script = f"Get-PnpDevice -Class Mouse | Where-Object {{ $_.InstanceId -like '{self.target_id}*' }} | {action} -Confirm:$false"
        
        try:
            return subprocess.run(
                ["powershell", "-NoProfile", "-Command", script],
                capture_output=True,
                text=True,
                check=True
            )
        except subprocess.CalledProcessError as e:
            logging.error(f"Erro no PowerShell: {e.stderr}")
            return None

    def disable(self):
        logging.info(f"Desabilitando dispositivo: {self.target_id}")
        self._run_ps_command("Disable-PnpDevice")

    def enable(self):
        logging.info(f"Reabilitando dispositivo: {self.target_id}")
        self._run_ps_command("Enable-PnpDevice")

    def temporary_lock(self, seconds: int):
        """Bloqueio temporário com reativação garantida."""
        if not is_admin():
            logging.error("ERRO: Este script precisa rodar como ADMINISTRADOR.")
            return

        try:
            self.disable()
            logging.info(f"Mouse bloqueado por {seconds}s.")
            time.sleep(seconds)
        except KeyboardInterrupt:
            logging.warning("Bloqueio interrompido pelo usuário.")
        finally:
            self.enable()
            logging.info("Ciclo de bloqueio finalizado.")

# --- Uso ---
if __name__ == "__main__":
    # Inicializa com o ID do seu logitech
    mouse = MouseController("HID\\VID_046D&PID_C534")
    mouse.temporary_lock(seconds=24)