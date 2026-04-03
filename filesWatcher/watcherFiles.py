import pygetwindow as gw

def listar_janelas_visiveis():
    # Obtém todos os títulos de janelas abertas
    janelas = gw.getAllTitles()
    if "Chat | Workcell Samsung - CAC | Microsoft Teams" in janelas:
        print('passei pelo array')
    if "Chat | Workcell Samsung - CAC | Microsoft Teams" not in janelas:
        print('passei pelo array not')
    print(janelas)
    print("Programas com janelas abertas:")
    for titulo in janelas:
        if titulo.strip():  # Filtra títulos vazios
            print(f"- {titulo}")

listar_janelas_visiveis()
