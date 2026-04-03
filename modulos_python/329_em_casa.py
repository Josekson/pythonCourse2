from threading import Thread
from threading import Lock
from time import sleep

class Ingressos:
    def __init__(self, estoque):
        self.estoque = estoque
        self.lock = Lock()

    def comprar(self, quantidade):
        self.lock.acquire()
        if  self.estoque < quantidade:
            print(f'NÃO TEMOS INGRESSO(S) SUFICIENTE')
            self.lock.release()
            return
        
        sleep(1)

        self.estoque = self.estoque - quantidade
        print(f'VOCÊ COMPROU {quantidade} INGRESSO(S).'
              f' AINDA TEMOS {self.estoque}')
        self.lock.release()

if __name__ == '__main__':
    ingressos = Ingressos(10)
    for i in range(1,20):
        t = Thread(target=ingressos.comprar,args=(i,))
        t.start()
    
    while t.is_alive():
        ...
    print(ingressos.estoque)
