from datetime import datetime, timedelta
from dataclasses import dataclass
from dateutil.relativedelta import relativedelta

@dataclass
class Pessoa:
    nome:str = 'Josekson'

p1 = Pessoa()
print(p1)

fmt = '%d/%m/%Y %H:%M:%S'

data1='20/04/1987 09:30:30'
data2='12/12/2022 08:20:20'
data = datetime(2025,4,12)
print(data)

data_um = datetime.strptime(data1,fmt)
data_dois = datetime.strptime(data2,fmt)

print(data_um,'<->',data_dois)
print(type(data_um))
x =120
time_from_log = timedelta(seconds=x)
data_tres = data_dois - time_from_log
print(data_tres)