import serial
import time


def OpenSerialPort(serie:str):
    # Configurações
    porta = 'COM6'
    baudrate = 9600
    comando = str(serie)

    try:
        # O 'with' garante que o ser.close() seja chamado ao final do bloco
        with serial.Serial(porta, baudrate, timeout=1) as ser:
            print(f"Conectado à {porta}...")
            
            # Aguarda o hardware estabilizar
            time.sleep(2)
            
            # Envia o comando (convertendo para bytes e adicionando quebra de linha)
            msg = (comando + '\n').encode('utf-8')
            ser.write(msg)
            
            print(f"Comando '{comando}' enviado!")
            
            # Lendo o retorno (opcional)
            resposta = ser.readline().decode('utf-8').strip()
            if resposta:
                print(f"Retorno: {resposta}")
                
    except serial.SerialException as e:
        print(f"Erro na porta serial: {e}")

if __name__ == "__main__":
    OpenSerialPort()