import tkinter as tk

def criar_alerta(mensagem):
    # Cria a janela principal
    root = tk.Tk()
    root.title("ALERTA DO SISTEMA")
    
    # Define o tamanho da janela e a cor de fundo como vermelho
    root.geometry("500x200")
    root.configure(bg='red')
    
    # Faz com que a janela fique por cima de todas as outras
    root.attributes('-topmost', True)

    # Adiciona o texto customizável
    label = tk.Label(
        root, 
        text=mensagem, 
        bg='red', 
        fg='white', 
        font=("Helvetica", 16, "bold"),
        wraplength=450
    )
    label.pack(expand=True)

    # Botão para fechar
    btn = tk.Button(root, text="OK", command=root.destroy, width=10)
    btn.pack(pady=20)

    root.mainloop()

# Exemplo de uso
criar_alerta("ERRO CRÍTICO: Verifique a pressão da caldeira imediatamente!")