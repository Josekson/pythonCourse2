from collections import deque

# Para LIFO, o tempo de operação é sempre o mesmo

list = [
    1,2,3,4,5,6,7,8,9
]

list.append(10)

print(list)

# TRABALHAR COMO FIFO, O TEMPO É MUITO ALTO DEVIDO PRECISAR ORGANIZAR
# TODOS OS DADOS

# OU SEJA, NUNCA TARBALHE AS LISTAS DO PYTHON COMO FILA ( FIFO )

list.insert(0,11)

print(list)

list.pop(0)

print(list)

# -------------------------------------------------------------------------

fila_correta = deque()

print('-------------------------------------------------------------------------')

print(fila_correta)
fila_correta.append(3)
fila_correta.append(4)
fila_correta.append(5)
print(fila_correta)
fila_correta.appendleft(2)
fila_correta.appendleft(1)
fila_correta.appendleft(0)
print(fila_correta)
fila_correta.pop()
print(fila_correta)
fila_correta.popleft()
print(fila_correta)

lista2 = [1,2,3,4,5]
lista_deque = deque(lista2)
print(lista_deque)
print(type(lista_deque))

lista_deque.appendleft(-1)
print(lista_deque)

lista_deque.popleft()
print(lista_deque)

print(lista_deque[3])