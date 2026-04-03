import os

file = 'josekson.txt'

caminho = os.path.join('C:','Users','4211331','OneDrive - Jabil','Documents','Python Learning','SecaoSix',file)
print(caminho,'\n')

dir, file = os.path.split(caminho)
print(dir)
print(file)

caminho_arquivo, extensao_arquivo = os.path.splitext(file)
print(caminho_arquivo)
print(extensao_arquivo)

print(os.path.exists(r'C:\Users\4211331\OneDrive - Jabil\Documents\Python Learning'))

#printar o caminho atual:
caminho_atual = print(os.path.abspath('.'))
str_caminho_atual = str(caminho_atual)

novo_caminho = os.path.join(str_caminho_atual,file)
print(novo_caminho)


#PEGAR PARTE FINAL DO CAMINHO (senao houver arquivo, ele vai retornar a ultima pasta)
print(caminho)
print(os.path.basename(caminho))

print(os.path.basename(dir))

#PEGAR APENAS O DIRETORIO E NÃO O NOME DO ARQUIVO
print(os.path.dirname(caminho))
os.path.getatime