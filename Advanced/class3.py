class CallMe:
    def __init__(self,phone):
        self.phone = phone

    def __call__(self, nome):
        print(f'O {nome} está chamando {self.phone}')
        return 123
    
    def TestSelenium():
        print('Isso quer dizer que o selenium pode fazer o que quiser')

call1 = CallMe('992487611')
retorno = call1('Josekson')

call2 = CallMe.TestSelenium()
print(retorno)