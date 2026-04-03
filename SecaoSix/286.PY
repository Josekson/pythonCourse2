import os
import math
from itertools import count

def convert_size(size_bytes):
   if size_bytes == 0:
       return "0B"
   size_name = ("B", "KB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB")
   i = int(math.floor(math.log(size_bytes, 1000)))
   p = math.pow(1024, i)
   s = round(size_bytes / p, 2)
   return "%s %s" % (s, size_name[i])

caminho = os.path.join('C:\\', 'Users', '4211331', 'OneDrive - Jabil','Documents','TestPerformance','GERECAO DE LOG TESTER PERFORMANCE.txt')
counter = count()

abraco = os.stat(caminho)
print(abraco.st_size)

raise SystemExit




for root, dirs, files in os.walk(caminho):
    the_counter = next(counter)
    print(the_counter, 'Pasta atual', root)

    for dir_ in dirs:
        print('  ', the_counter, 'Dir:', dir_)

    for file_ in files:
        caminho_completo_arquivo = os.path.join(root, file_)
        size = os.path.getsize(caminho_completo_arquivo)
        size_converted = convert_size(size)
        print('  ', the_counter, 'FILE:', caminho_completo_arquivo,size_converted)


