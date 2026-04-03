from openpyxl import Workbook
from openpyxl import load_workbook
from pathlib import Path

ROOT_FOLDER = Path(__file__).parent
WORKBOOK_FOLDER = ROOT_FOLDER / 'workbook.xlsx'

workbook = load_workbook(WORKBOOK_FOLDER)

sheet_name = 'josekson'

worksheet = workbook[sheet_name]

for row in worksheet.iter_rows(min_row=2):
    for cell in row:
        if cell.value == 'Maria':
            worksheet.cell(cell.row,2,80)

workbook.save(WORKBOOK_FOLDER)


wb = Workbook()
wb.create_sheet('josekson',0)
worksheet2 = wb['josekson']
 
wb.remove(wb['Sheet'])
worksheet2.append(['1',2,3,4])


WORKBOOK_FOLDER = ROOT_FOLDER / 'teste.xlsx'
wb.save(WORKBOOK_FOLDER)