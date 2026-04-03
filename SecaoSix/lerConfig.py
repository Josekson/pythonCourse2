from pathlib import Path
from datetime import datetime
from time import sleep


arquivo = Path("C:\\Config\\config.ini")
timestamp =arquivo.stat().st_atime 
#print(timestamp)

data = datetime.fromtimestamp(timestamp)
print(data)
print("Waiting 5s")


import configparser
import json
# Inicializa o parser
config = configparser.ConfigParser()

# Lê o arquivo
config.read("C:\\Config\\config.ini")
result_config = config.__dict__["_sections"]
#print(result_config)
string = json.dumps(result_config,indent=2,ensure_ascii=False)
print(string)
raise SystemExit
# Acessando os dados (como se fosse um dicionário)
projeto = config['GERAL']['nome_projeto']
porta = config['BANCO_DADOS']['porta']

print(f"Projeto: {projeto}")
print(f"Porta do Banco: {porta}")