import tkinter as tk

def solicitar_dados(pergunta):
    # Configuração da janela
    root = tk.Tk()
    root.title("Entrada de Dados Requerida")
    root.geometry("400x200")
    root.configure(bg='#2c3e50') # Um azul escuro para contraste, ou 'red' se preferir
    root.attributes('-topmost', True)

    # Variável para armazenar a resposta
    resposta = tk.StringVar()

    # Label da pergunta
    label = tk.Label(
        root, 
        text=pergunta, 
        bg='#2c3e50', 
        fg='white', 
        font=("Arial", 12, "bold"),
        pady=20
    )
    label.pack()

    # Campo de digitação (Input)
    entrada = tk.Entry(root, textvariable=resposta, font=("Arial", 14), width=30)
    entrada.pack(pady=10)
    entrada.focus_set() # Já coloca o cursor no campo para o operador digitar direto

    # Função para fechar a janela ao clicar no botão ou dar Enter
    def enviar(event=None):
        root.destroy()

    # Botão de confirmação
    botao = tk.Button(
        root, 
        text="CONFIRMAR", 
        command=enviar, 
        bg='#27ae60', 
        fg='white', 
        font=("Arial", 10, "bold"),
        padx=20
    )
    botao.pack(pady=20)

    # Permite que o operador aperte "Enter" para confirmar
    root.bind('<Return>', enviar)

    root.mainloop()
    
    return resposta.get()

# --- Exemplo de Uso ---
nome_operador = solicitar_dados("Digite o código do operador:")
print(f"O operador digitou: {nome_operador}")