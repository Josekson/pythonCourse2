from datetime import datetime
from PIL import Image
import time
filePath = "\\\\BRMANM0TE01\\JEMSts\\Josekson\\Lavagem_Bandeja\\database.txt"

serialNumber = input("Escaneie o serial: ")

data = datetime.now()
data = data.strftime('%d/%m/%Y')
print(data)

linha = f'{serialNumber}*{data}\n'

with open(filePath,'a',encoding='utf-8') as f:
    f.write(linha)



print(f'Bandeja {serialNumber} Registrada com Sucesso')