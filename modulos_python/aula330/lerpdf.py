from PyPDF2 import PdfReader, PdfWriter, PdfMerger
from pathlib import Path

CAMINHO_ROOT = Path(__file__).parent
CAMINHO_ANTIGO = CAMINHO_ROOT / 'pdfs_originais'
CAMINHO_NOVOS = CAMINHO_ROOT / 'arquivos_novos'
RELATORIO_BACEN = CAMINHO_ANTIGO / 'R20260102.pdf'

CAMINHO_NOVOS.mkdir(exist_ok=True)

reader = PdfReader(RELATORIO_BACEN)

readerLenght = len(reader.pages)
print('O PDF TEM :', readerLenght,'PÁGINAS',end='\n\n')

paginas = reader.pages

pagina1 = paginas[1]

pagina1_letras = pagina1.extract_text()

print(pagina1_letras)
#writer.add_page(pagina1)

# SEPARAR O PDF EM VÁRIAS PÁGINAS
'''cont = 0
for page in paginas:
    writer = PdfWriter()
    with open(CAMINHO_NOVOS / f'novo_{cont}.pdf','wb') as f:
        writer.add_page(page)
        writer.write(f)
    cont+=1'''



# JUNTAR PDFS
merger = PdfMerger()

array = [
    CAMINHO_NOVOS / 'novo_1.pdf',
    CAMINHO_NOVOS / 'novo_0.pdf',
]

for i in array:
    merger.append(i)

with open(CAMINHO_NOVOS / 'JUNTO.PDF','wb') as f3:
    merger.write(f3)