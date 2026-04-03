import tkinter as tk

class AlertaPulsanteManual:
    def __init__(self, mensagem):
        self.root = tk.Tk()
        self.root.title("ALERTA CRÍTICO - REQUER AÇÃO")
        
        # Garante que a tela fique na frente de tudo
        self.root.attributes('-topmost', True)
        
        # Configuração de tamanho e centralização
        largura, altura = 500, 300
        self.centralizar(largura, altura)
        
        # Estado inicial da cor
        self.cor_fundo = "red"
        self.root.configure(bg=self.cor_fundo)

        # Label da mensagem
        self.label = tk.Label(
            self.root, 
            text=mensagem, 
            font=("Helvetica", 18, "bold"),
            bg=self.cor_fundo,
            fg="white",
            wraplength=450,
            pady=30
        )
        self.label.pack(expand=True, fill='both')

        # Botão OK (Este é o único jeito de fechar)
        self.botao = tk.Button(
            self.root, 
            text="ESTOU CIENTE (OK)", 
            command=self.root.destroy, # Fecha a janela
            font=("Arial", 12, "bold"),
            bg="white",
            fg="black",
            padx=20,
            pady=10
        )
        self.botao.pack(pady=20)

        # Inicia o efeito de pulsação
        self.pulsar()
        
        self.root.mainloop()

    def centralizar(self, l, a):
        px = (self.root.winfo_screenwidth() // 2) - (l // 2)
        py = (self.root.winfo_screenheight() // 2) - (a // 2)
        self.root.geometry(f"{l}x{a}+{px}+{py}")

    def pulsar(self):
        # Alterna entre Vermelho e Preto para ser bem alarmante
        if self.cor_fundo == "red":
            self.cor_fundo = "black"
            cor_texto = "white"
        else:
            self.cor_fundo = "red"
            cor_texto = "white"

        self.root.configure(bg=self.cor_fundo)
        self.label.configure(bg=self.cor_fundo, fg=cor_texto)
        
        # O botão também pode mudar de cor para acompanhar, se desejar:
        # self.botao.configure(highlightbackground=cor_texto)

        # Agenda a próxima troca de cor (500ms = 0.5 segundo)
        self.root.after(500, self.pulsar)

# --- Execução ---
AlertaPulsanteManual("ERRO NO SISTEMA!\n\nO operador deve verificar a máquina antes de prosseguir.")