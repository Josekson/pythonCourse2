class MyOpen():

    def __init__(self,caminho_arquivo,modo):
        self.caminho_arquivo = caminho_arquivo
        self.modo = modo
        self.arquivo = None        

    def __enter__(self):
        print('ABRINDO ARQUIVO')
        self.arquivo = open(self.caminho_arquivo,self.modo,encoding='utf8')
        return self.arquivo
    
    def __exit__(self,class_exception_,value_,traceback_):
        print('FECHANDO ARQUIVO')
        self.arquivo.close()

        raise class_exception_('PLACA FORA DE ROTA!')

        print(class_exception_)
        print(value_)
        print(traceback_)



        return True
    
instancia = MyOpen('aula.txt','a+')

with instancia as arquivo:
    arquivo.write('Eu sei jemsts1')
    arquivo.seek(0)
    arquivo.write('Eu sei jemsts2',123)
    ('Eu sei jemsts2')
    print('WITH', arquivo)