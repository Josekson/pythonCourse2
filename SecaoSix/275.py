from datetime import datetime

data_str = '2025@05@07->07:54:41'

data_dateType = datetime.strptime(data_str,'%Y@%m@%d->%H:%M:%S')
print(data_dateType)

data_format = data_dateType.strftime('%d/%m/%Y -salada- %H:%M:%S')
print(data_format)