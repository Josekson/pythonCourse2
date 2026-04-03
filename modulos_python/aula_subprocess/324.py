import subprocess
import sys
from pathlib import Path

system = sys.platform
CAMINHO_ROOT = Path(__file__).parent
CAMINHO_VIDEO = CAMINHO_ROOT / 'videoplayback.mp4'

cmd = f'ffmpeg -i {CAMINHO_VIDEO} output.mp3'

result = subprocess.run(
    cmd,
    shell=True,
    capture_output=True,
    text=True
)

print(result.returncode)
print(result.stdout)
print('ERROS: INICIO')
print(result.stderr)
print('ERROS: FIM')
print(result.args)