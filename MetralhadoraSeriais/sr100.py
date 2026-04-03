import socket
from time import sleep
SR100_IP = "192.168.100.100"
SR100_PORT = 9004
def leitura_sr100():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(2)
        s.connect((SR100_IP, SR100_PORT))
        print(s)
        print("Conectado ao SR-100")
        while True:
            s.sendall(b'LON\r')
            resposta = s.recv(1024)
            print('binario: ',resposta)
            texto = resposta.decode("utf-8", errors="ignore")
            print(texto)
            sleep(1)
            

leitura_sr100()