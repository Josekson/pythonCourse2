import tkinter as tk

class AlertaPulsante:
    def __init__(self, mensagem):
        self.root = tk.Tk()
        self.root.title("ALERTA CRÍTICO")
        self.root.attributes('-topmost', True)
        
        # Configuração de tamanho e centralização
        largura, altura = 500, 250
        self.centralizar(largura, altura)
        
        # Estado inicial da cor
        self.cor_fundo = "red"
        self.root.configure(bg=self.cor_fundo)

        # Rótulo da mensagem
        self.label = tk.Label(
            self.root, 
            text=mensagem, 
            font=("Helvetica", 18, "bold"),
            bg=self.cor_fundo,
            fg="white",
            wraplength=450
        )
        self.label.pack(expand=True, fill='both')

        # Inicia a pulsação
        self.pulsar()
        
        # Fechar após 5 segundos (opcional)
        self.root.after(5000, self.root.destroy)
        self.root.mainloop()

    def centralizar(self, l, a):
        px = (self.root.winfo_screenwidth() // 2) - (l // 2)
        py = (self.root.winfo_screenheight() // 2) - (a // 2)
        self.root.geometry(f"{l}x{a}+{px}+{py}")

    def pulsar(self):
        # Alterna entre Vermelho e Branco (ou Vermelho Escuro/Claro)
        if self.cor_fundo == "red":
            self.cor_fundo = "white"
            cor_texto = "black"
        else:
            self.cor_fundo = "red"
            cor_texto = "white"

        self.root.configure(bg=self.cor_fundo)
        self.label.configure(bg=self.cor_fundo, fg=cor_texto)

        # Reagenda a função para daqui a 500ms (meio segundo)
        self.root.after(500, self.pulsar)

# Execução
AlertaPulsante("PLACA FORA DE ROTA!\nA PLACA ESTÁ NA FILA DE")