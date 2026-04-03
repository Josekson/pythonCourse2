from datetime import datetime


data = datetime.now().timestamp()
print(data)

data_de_volta = datetime.fromtimestamp(data)
print(data_de_volta)
data_formatada = data_de_volta.strftime('%d%m%Y_%H%M%S')
print(data_formatada)