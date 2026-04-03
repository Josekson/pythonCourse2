import serial
import time

# Configurações - AJUSTE A PORTA COM AQUI
PORTA_COM = 'COM3' 
BAUD_RATE = 9600

def ler_scanner():
    try:
        # Abrimos a conexão com um timeout de 5 segundos para não travar o Python
        with serial.Serial(PORTA_COM, BAUD_RATE, timeout=5) as scanner:
            print(f"--- Conectado em {PORTA_COM} ---")

            # Comandos hexadecimais da Honeywell
            LIGAR_GATILHO = b'\x16T\x0d'
            
            # Limpa qualquer lixo que esteja no buffer antes de começar
            scanner.reset_input_buffer()

            # 1. Envia o comando para "puxar o gatilho"
            print("Enviando comando de gatilho...")
            scanner.write(LIGAR_GATILHO)

            # 2. Aguarda a resposta (o código de barras)
            # readline() espera até receber um [CR] (Enter) do scanner ou o timeout
            print("Aguardando leitura do código...")
            resposta_raw = scanner.readline()

            if resposta_raw:
                # Decodifica os bytes para texto (remove espaços e quebras de linha)
                codigo_limpo = resposta_raw.decode('utf-8').strip()
                print(f"✅ SUCESSO! Código lido: {codigo_limpo}")
                return codigo_limpo
            else:
                print("⚠️ TIMEOUT: O scanner não leu nada ou o comando falhou.")
                return None

    except serial.SerialException as e:
        print(f"❌ ERRO DE CONEXÃO: {e}")
    except Exception as e:
        print(f"❌ ERRO INESPERADO: {e}")

# Executa a função
if __name__ == "__main__":
    resultado = ler_scanner()