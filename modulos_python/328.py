from time import sleep
from threading import Thread

'''
    OUTRA MANEIRA DE USAR THREADS(FAZER O PYTHON EXECUTAR PROCESSOS EM PARALELO)
    1° PASSO: CRIAR UMA FUNÇAO
    2° PASSO: JOGAR ESSA FUNCAO DENTRO DA CLASSE THREAD E COLOCANDO ESTA FUNCAO NO PARÂMETRO TARGET
    OBS.: SE A FUNÇÃO TEM PARÂMETROS, DEVE-SE PASSAR ESSES PARÂMETROS DENTRO DE ARGS DA CLASSE THREADS. ESSE 
    ARGS VEM DENTRO DE UMA TUPLA

'''

def vai_demorar(tempo,texto):
    sleep(tempo)
    print(texto)

t = Thread(target=vai_demorar,args=(5,'Olá Jabil 1'))
t.start()

t2 = Thread(target=vai_demorar,args=(1,'Olá Jabil 2'))
t2.start()

t3 = Thread(target=vai_demorar,args=(2,'Olá Jabil 3'))
t3.start()

while t2.is_alive():
    print('Esperando Thread 2')
    sleep(2)

for i in range(20):
    print(i)
    sleep(.5)