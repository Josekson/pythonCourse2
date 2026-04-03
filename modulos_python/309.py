import sys

argumentos = sys.argv
qtd_argumentos = len(argumentos)


if qtd_argumentos <= 1:
    print("VOCÊ NÃO PASSOU ARGUMENTOS!")
else:
    try:
        print(f"VOCÊ PASSOU ARGUMENTOS: {argumentos[1:]}")
        print(f'Faça alguma coisa com o argumento: {argumentos[1]}')
        print(f'Faça alguma outra coisa com o argumento: {argumentos[-1]}')
    except Exception as e:
        print(e)