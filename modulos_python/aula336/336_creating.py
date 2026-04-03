from pathlib import Path

from openpyxl import Workbook
from openpyxl.worksheet.worksheet import Worksheet

ROOT_FOLDER = Path(__file__).parent
WORKBOOK_FOLDER = ROOT_FOLDER / 'workbook.xlsx'

workbook = Workbook()

# CRIEI A PLANILHA
sheet_name = 'josekson'
workbook.create_sheet(sheet_name,0)

# SELECIONEI A PLANILHA
worksheet:Worksheet = workbook[sheet_name]

# REMOVENDO UMA PLANILHA
workbook.remove(workbook['Sheet'])

print(workbook.sheetnames)
# Criando cabeçalho
worksheet.cell(1,1,'Nome')
worksheet.cell(1,2,'Idade')
worksheet.cell(1,3,'Nota')

students = [
    ['Joao',14,5.5],
    ['Maria',13,9.7],
    ['Luiz',15,8.8],
    ['Alberto',16,10]
]

'''for row_student,array_student in enumerate(students,start=2):
    for collumm_student, datas in enumerate(array_student,start=1):
        print(row_student,collumm_student, datas)
        worksheet.cell(row_student,collumm_student,datas)'''

for student in students:
    worksheet.append(student)

workbook.save(WORKBOOK_FOLDER)