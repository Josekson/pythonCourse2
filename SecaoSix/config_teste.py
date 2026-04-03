import configparser


def configRead(address="C:\\Config\\config.ini"):
    config = configparser.ConfigParser()
    config.read(address)
    content = config.__dict__["_sections"]
    username = content["AUTHENTICATION"]["username"].strip()
    password = content["AUTHENTICATION"]["password"].strip()
    return (username,password) 

tupla = configRead()
print(tupla)
print(tupla[0])
print(tupla[1])
