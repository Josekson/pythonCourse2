from random import randint
num = randint(1,3)
def vai():
    global num
    print('1°: ',num)
    if num == 1:
        num = randint(1,3)
        print('2°: ',num)
        vai()
        return 
        print('vai1_fim depois do return')
    print('vai1_fim depois do return')



vai()