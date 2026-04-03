from argparse import ArgumentParser

parser = ArgumentParser()
parser.add_argument('-b','--basic',
                    help='Esta é uma mensagem de teste Jabil', #Colocar uma frase para dizer o que este comando faz
                    #type=list, #Dizer qual tipo do comando
                    metavar='', #Coloca vazio
                    #default='Aqui está o valor padrão de basic', #Senao for passado nenhum valor, este será o valor padrão do argumento
                    required=False, #Dizer se este comando é obrigatorio ou nao
                    #nargs='+', #adicionar num vetor quando passar mais de um argumento para o comando
                    action='append' #Recebe o argumento mais de uma vez e coloca numa lista. OBS.: MAS AGORA É NECESSARIO MUDAR O TIPO PRA UMA LISTA
                    )


args = parser.parse_args()
#print(args)
if args.basic is None:
    #print('Voce não passou argumento basic')
    print(args.basic)
else:
    print(f"Você passou o argumento basic {args.basic[0]}")