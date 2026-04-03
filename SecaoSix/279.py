from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

DATA_INICIO = '20/12/2020'
QTY_PAGAMENTO_EM_ANOS = 5
DIVIDA = 1_000_000
N_PARCELAS = 5*12
PAGAMENTO_MENSAL = round(DIVIDA/N_PARCELAS,2)
PAGAMENTO_MENSAL_STR = str(PAGAMENTO_MENSAL).replace('.',',')
PAGAMENTO_MENSAL_STR_FMT = PAGAMENTO_MENSAL_STR[:2]+'.'+ PAGAMENTO_MENSAL_STR[2:]
print(N_PARCELAS)
print(PAGAMENTO_MENSAL_STR)
print(PAGAMENTO_MENSAL_STR_FMT)

data_inicio2datetime = datetime.strptime(DATA_INICIO,'%d/%m/%Y')
print(data_inicio2datetime)

data_fim = data_inicio2datetime + relativedelta(years=5)
print(data_fim)

data_dif = data_fim-data_inicio2datetime
print(data_dif)
data_dif_relativedelta = relativedelta(days=data_dif.days)

data_count = data_inicio2datetime

raise SystemExit
for i in range(N_PARCELAS):
    data_count_fmt = data_count.strftime('%d/%m/%Y')
    string = f'{data_count_fmt} R$ {PAGAMENTO_MENSAL_STR_FMT}'
    print(string)
    data_count += relativedelta(months=1)

print(i)
    