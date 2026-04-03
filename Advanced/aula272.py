from collections import namedtuple

Cartas = namedtuple(
    'Carta',['nome','naipe'],
    defaults=['NOME','NAIPE']
    
)
as_espadas = Cartas('A')
print(as_espadas)
print(as_espadas.nome)
print(as_espadas.naipe)
print('')
print(as_espadas[0])
print(as_espadas[1])
print('')
print(as_espadas._fields)
print('')
print(as_espadas._field_defaults)
print('')
for i in as_espadas:
    print(i)
print('')
print(as_espadas._asdict())
lista = 'aa'
list(lista)
print(lista,type(lista))