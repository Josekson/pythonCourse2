import calendar
lista = list(calendar.day_name)
number_of_day = calendar.weekday(2025,11,1)
print(number_of_day)
print(lista[number_of_day])
ultimo_dia_mes = calendar.monthrange(2025,11)
print(ultimo_dia_mes[-1])
calendario_total = calendar.calendar(2025)
print(calendario_total)
mes = calendar.month(2025,11)
print(mes)
enumerate