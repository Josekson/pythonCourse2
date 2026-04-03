import os
import shutil

HOME = os.path.expanduser('~')


DESKTOP = os.path.join(HOME,'OneDrive - Jabil','Desktop')

PASTA_ORGIGINAL = os.path.join(DESKTOP,'FILTRO_DE_TUDO')
NOVA_PASTA = os.path.join(DESKTOP,'NOVA_PASTA')


# o unlink apaga pastas e nao vai pra lixeira, apaga de vez! 
#o os.unlink so serve para apagar uma pasta vazia, que nao tem nada
#os.unlink(NOVA_PASTA)


#o shutil.rmtree apaga tudo o que tem dentro de uma pasta, inclusive subpastas, etc.
#shutil.rmtree(NOVA_PASTA,ignore_errors=True)

#o copytree copia todas as subpastas dentro de uma pasta e leva pro novo caminho que voce forneceu
shutil.copytree(PASTA_ORGIGINAL,NOVA_PASTA,dirs_exist_ok=True) 


#mover e renomear é mesma coisa. MOVER == RENOMEAR
shutil.move(NOVA_PASTA,DESKTOP+'\\PASTA_JK')