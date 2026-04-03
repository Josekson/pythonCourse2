from contextlib import contextmanager

@contextmanager
def my_open(caminho_arquivo,modo):
    try:
        print('ABRINDO ARQUIVO')
        file = open(caminho_arquivo,modo,encoding='utf8')
        yield file
    except Exception as e:
        print(f'Ocorreu uma exception: {e}')
    finally:
        print('FECHANDO ARQUIVO')
        file.close()

with my_open('class2.txt','w') as file:
    file.write('Linha 1\n')
    file.write('Linha 2\n',123)
    print('WITH')