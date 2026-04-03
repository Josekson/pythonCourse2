from datetime import datetime

fmt = '%d/%m/%Y'
#data = datetime(2025,11,20,3,37,37)
data_str = '2025-11-20 3:44:37'
data_str_to_datetime = datetime.strptime(data_str,'%Y-%m-%d %H:%M:%S')
data_fmt = data_str_to_datetime.strftime(fmt)
print(data_str_to_datetime)
print(data_fmt)
print(data_str_to_datetime.year)
print(data_str_to_datetime.hour)
print(data_str_to_datetime.minute)