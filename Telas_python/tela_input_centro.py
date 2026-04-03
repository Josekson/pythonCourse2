import tkinter as tk

def centralizar_janela(janela, largura, altura):
    # Obtém a largura e altura da tela do computador
    largura_tela = janela.winfo_screenwidth()
    altura_tela = janela.winfo_screenheight()

    # Calcula as coordenadas X e Y para o centro
    pos_x = (largura_tela // 2) - (largura // 2)
    pos_y = (altura_tela // 2) - (altura // 2)

    # Define a geometria: "larguraxaltura+X+Y"
    janela.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

def solicitar_dados_centralizado(pergunta):
    root = tk.Tk()
    root.title("Entrada de Dados")
    root.attributes('-topmost', True)
    root.configure(bg="#3c2bc0") # Vermelho escuro para atenção

    # Definimos o tamanho desejado da janela
    largura_janela = 780
    altura_janela = 440

    # Chamamos a função de centralizar
    centralizar_janela(root, largura_janela, altura_janela)

    resposta = tk.StringVar()

    tk.Label(root, text=pergunta, bg="#3c2bc0", fg='white', 
             font=("Arial", 12, "bold"), pady=20).pack()

    entrada = tk.Entry(root, textvariable=resposta, font=("Arial", 14))
    entrada.pack(pady=10)
    entrada.focus_set()

    def enviar(event=None):
        root.destroy()

    tk.Button(root, text="CONFIRMAR", command=enviar, bg='white', fg='black', 
              font=("Arial", 10, "bold"), padx=20).pack(pady=20)

    root.bind('<Return>', enviar)
    root.mainloop()
    
    return resposta.get()

# Teste
dado = solicitar_dados_centralizado("Digite o número do lote:")
print(f"Lote registrado: {dado}")