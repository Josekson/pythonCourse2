from openpyxl import Workbook
from openpyxl.worksheet.worksheet import Worksheet
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
import os


load_dotenv()


DIR = os.getenv('Dir').strip()


def createSheet(ecn,pallet,lista:list):

    header = ['ecn','pallet','serial']

    wb = Workbook()
    sheet:Worksheet = wb.active
    sheet.title = "plan1"

    sheet.append([header])

    for serial in lista:
        sheet.append([ecn,pallet,serial])

    actual_date = datetime.now().timestamp()
    name_file = f'{ecn}_{actual_date}.xlsx'         
    file = Path.joinpath(DIR,name_file)
    wb.save(file)