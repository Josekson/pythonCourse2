import re

NUM_OR_DOT_REGEX = re.compile(r'^[0-9.]$')

def isNumOrDot(string:str):
    return bool(NUM_OR_DOT_REGEX.search(string))

def isValidNumber(string:str):
    try:
        float(string)
        #print('NÚMERO VÁLIDO!')
        return True
    except ValueError:
        #print('NÚMERO INVÁLIDO!')
        return False

def isEmpity(string:str):
    return len(string) == 0

