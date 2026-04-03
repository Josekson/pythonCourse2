import subprocess
import sys
import ctypes
import time

def is_admin():
    """Verifica se o script está rodando com privilégios de administrador."""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def executar_como_admin():
    """Solicita elevação de privilégios e reexecuta o script."""
    print("Solicitando privilégios de administrador...")
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    sys.exit() # Encerra a instância sem permissão

def desabilitar_mouse(segundos=24):
    """Executa o comando PowerShell para desabilitar o mouse."""
    
    # Comando PowerShell otimizado
    ps_command = f"""
    $d = Get-PnpDevice -PresentOnly -Class Mouse | Where-Object {{ $_.InstanceId -like 'HID\\VID*' -and $_.Status -ne 'Error' }} | Select-Object -First 1
    if (-not $d) {{ Write-Error "Nenhum mouse USB encontrado."; exit 1 }}
    
    Write-Host "Desabilitando: $($d.FriendlyName)"
    Disable-PnpDevice -InstanceId $d.InstanceId -Confirm:$false
    
    Start-Sleep -Seconds {segundos}
    
    Enable-PnpDevice -InstanceId $d.InstanceId -Confirm:$false
    Write-Host "Mouse reabilitado."
    """

    print(f"Tentando desabilitar o mouse por {segundos} segundos...")
    
    try:
        # Executa o powershell e espera o resultado
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_command],
            check=True,
            capture_output=True,
            text=True
        )
        print("Saída do PowerShell:\n", result.stdout)
    except subprocess.CalledProcessError as e:
        print("Erro ao executar comando PowerShell:")
        print(e.stderr)

if __name__ == "__main__":
    if is_admin():
        # Se já for admin, executa a lógica principal
        desabilitar_mouse(24)
        input("Pressione Enter para fechar...") # Para manter a tela aberta e ver o resultado
    else:
        # Se não for admin, pede permissão
        executar_como_admin()