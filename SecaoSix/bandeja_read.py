from datetime import datetime
import os

codigo_bandeja = input("\nDigite a bandeja aqui: ")
os.system('cls')
filePath = "\\\\BRMANM0TE01\\JEMSts\\Josekson\\Lavagem_Bandeja\\database.txt"
date_format = "%d/%m/%Y"
data_atual = datetime.now()

with open(filePath,'r',encoding='utf-8') as f:
    while True:
        frase = f.readline()
        lista = frase.split('*',2)
        if frase == "":
            print("Bandeja não registrada")
            break
        if lista[0]==codigo_bandeja:
            lista[1] = lista[1].strip()
            data_lista2date = datetime.strptime(lista[1],date_format)
            data_dif = data_atual - data_lista2date
            if data_dif.days<=7:
                print('Placa dentro do prazo!')
                break
            else:
                print('Placa fora do prazo!')
                break

os.system('python SecaoSix\\bandeja_read.py')