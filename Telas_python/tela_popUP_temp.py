import tkinter as tk

_app_info = tk.Tk()
LARGURA_SISTEMA = _app_info.winfo_screenwidth()
ALTURA_SISTEMA = _app_info.winfo_screenheight()
_app_info.destroy() # Fecha a instância temporária imediatamente

#def calcular_posicao_central(largura_janela, altura_janela):
"""Retorna a string de geometria para centralizar com base nos valores globais"""

largura_janela=720 
altura_janela=480
pos_x = (LARGURA_SISTEMA // 2) - (largura_janela // 2)
pos_y = (ALTURA_SISTEMA // 2) - (altura_janela // 2)
pos_central = f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}"

def alerta_temporario(mensagem, tempo_ms=2000):
    # Configuração da janela
    root = tk.Tk()
    root.title("Aviso Rápido")
    root.geometry(pos_central)
    root.configure(bg='green')
    
    # Garante que apareça sobre outros apps
    root.attributes('-topmost', True)
    
    # Remove as bordas da janela (opcional, para parecer um splash screen)
    # root.overrideredirect(True) 

    # Texto do alerta
    label = tk.Label(
        root, 
        text=mensagem, 
        bg='green', 
        fg='white', 
        font=("Arial", 28, "bold"),
        wraplength=350
    )
    label.pack(expand=True)

    # Agenda o fechamento da janela
    # tempo_ms: 2000ms = 2 segundos
    root.after(tempo_ms, root.destroy)

    root.mainloop()

# Chamada da função
alerta_temporario("PLACA ENVIADA AO MES COM SUCESSO!", 2000)