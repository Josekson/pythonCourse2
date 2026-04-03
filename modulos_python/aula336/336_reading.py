from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.worksheet.worksheet import Worksheet

ROOT_FOLDER = Path(__file__).parent
WORKBOOK_FOLDER = ROOT_FOLDER / 'workbook.xlsx'

# CARREGAR ARQUIVO EXISTENTE
workbook: Workbook = load_workbook(WORKBOOK_FOLDER)

# NOME DA PLANILHA
sheet_name = 'josekson'
# SELECIONEI A PLANILHA
worksheet:Worksheet = workbook[sheet_name]

#ALTERA CELULA DA PLANILHA
for row in worksheet.iter_rows(min_row=2):
    for cell in row:
        if cell.value == 'Maria':
            worksheet.cell(cell.row,2,25)
        print(cell.value,end='\t')
    print()


# SALVA PLANILHA
workbook.save(WORKBOOK_FOLDER)