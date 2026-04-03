import os
from pathlib import Path
import shutil
from zipfile import ZipFile

CAMINHO_RAIZ = Path(__file__).parent
CAMINHO_ZIP_DIR = Path.joinpath(CAMINHO_RAIZ,'aula307_diretorio_zip')
CAMINHO_COMPACTADO = Path.joinpath(CAMINHO_RAIZ,'aula307_compactado.zip')
CAMINHO_DESCOMPACTADO = Path.joinpath(CAMINHO_RAIZ,'aula307_descompactado')

shutil.rmtree(CAMINHO_ZIP_DIR,ignore_errors=True)
Path.unlink(CAMINHO_COMPACTADO,missing_ok=True)
shutil.rmtree(str(CAMINHO_COMPACTADO).replace('.zip',''),ignore_errors=True)
shutil.rmtree(CAMINHO_DESCOMPACTADO,ignore_errors=True)


CAMINHO_ZIP_DIR.mkdir(exist_ok=True)

def criar_arquivos(qtd:int,zip_dir:Path):
    for i in range(qtd):
        texto = f"arquivo_{i}"
        arquivo = Path.joinpath(zip_dir,f'{texto}.txt')
        with open(arquivo,'w',encoding='utf-8') as file:
            file.write(texto)

criar_arquivos(10,CAMINHO_ZIP_DIR)

#criar zip
with ZipFile(CAMINHO_COMPACTADO,'w') as zip:
    for root, dirs, files in os.walk(CAMINHO_ZIP_DIR):
        for file in files:
            zip.write(os.path.join(root,file),file)

#ler zip
with ZipFile(CAMINHO_COMPACTADO,'r') as zip2:
    for arquivo in zip2.namelist():
        print(arquivo)

#desempacotar zip
with ZipFile(CAMINHO_COMPACTADO,'r') as zip3:
    zip3.extractall(CAMINHO_DESCOMPACTADO)
