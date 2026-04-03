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



class AlertaPulsanteManual:
    def __init__(self, mensagem):
    #def __init__(self, mensagem, largura=largura_janela, altura=altura_janela):    
        self.root = tk.Tk()
        self.root.title("ALERTA DO SISTEMA")
        self.root.attributes('-topmost', True)
        
        # Usa a função que utiliza as variáveis globais
        self.root.geometry(pos_central)
        #self.root.geometry(pos_central(largura, altura))
        
        # Bloqueia o "X" da janela (obriga a clicar no botão OK)
        self.root.protocol("WM_DELETE_WINDOW", lambda: None)

        self.cor_fundo = "red"
        self.root.configure(bg=self.cor_fundo)

        self.label = tk.Label(
            self.root, text=mensagem, font=("Helvetica", 28, "bold"),
            bg=self.cor_fundo, fg="white", wraplength=largura_janela-50
        )
        self.label.pack(expand=True, fill='both')

        tk.Button(
            self.root, text="OK, ENTENDIDO", 
            command=self.root.destroy,
            font=("Arial", 11, "bold"), bg="white"
        ).pack(pady=20)

        self.pulsar()
        self.root.mainloop()

    def pulsar(self):
        self.cor_fundo = "black" if self.cor_fundo == "red" else "red"
        self.root.configure(bg=self.cor_fundo)
        self.label.configure(bg=self.cor_fundo)
        self.root.after(500, self.pulsar)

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


def alerta_temporario_fail(mensagem, tempo_ms=2000):
    # Configuração da janela
    root = tk.Tk()
    root.title("Aviso Rápido")
    root.geometry(pos_central)
    root.configure(bg='red')
    
    # Garante que apareça sobre outros apps
    root.attributes('-topmost', True)
    
    # Remove as bordas da janela (opcional, para parecer um splash screen)
    # root.overrideredirect(True) 

    # Texto do alerta
    label = tk.Label(
        root, 
        text=mensagem, 
        bg='red', 
        fg='white', 
        font=("Arial", 28, "bold"),
        wraplength=350
    )
    label.pack(expand=True)

    # Agenda o fechamento da janela
    # tempo_ms: 2000ms = 2 segundos
    root.after(tempo_ms, root.destroy)
    root.mainloop()

if __name__=="__main__":
    alerta_temporario_fail("FALHA AO ENVIAR MES")