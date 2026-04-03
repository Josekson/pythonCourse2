class Mylist:
    def __init__(self):
        self._data = {}
        self._index = 0
    
    def append(self,valor):
        self._data[self._index] = valor
        self._index+=1


if __name__ == '__main__':
    lista = Mylist()
    print(lista._data)
    lista.append('Maria')
    print(lista._data)
    lista.append('jose')
    print(lista._data)