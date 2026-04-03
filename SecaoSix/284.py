import os

#print(os.system(r'start \\10.56.17.36'))
#print(os.system(r'cmdkey /add:10.56.17.36 /user:jabil\SVCMAN_TORT /pass:ro8brnps8g=)k8#5X%UQ~'))

caminho = os.path.join('C:\\','DGS','LOGS')
print(caminho)

files = os.listdir(caminho)
#print(files)

for i in files:
    print(i)
    caminho_novo = os.path.join(caminho,i)
    bola = os.path.isdir(caminho_novo)
    if bola:
        print(caminho_novo)
        files2 = os.listdir(caminho_novo)
        for j in files2:
            print("         |")
            print('         ------------------',j)
