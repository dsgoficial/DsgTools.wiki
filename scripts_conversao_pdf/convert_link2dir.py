# -*- coding: utf-8 -*-

import os

dirBaseLocal = os.path.dirname(os.path.abspath(__file__)) + "/../" # diretório base local
md_dir = dirBaseLocal + r'scripts_conversao_pdf/out/consolidado.md' # md bruto de saída 
md_dir_out = dirBaseLocal + r'scripts_conversao_pdf/out/Manual_DSG_Tools.md' # md refinado - pronto para o início do bloco de conversão para PDF
img_dir_git_dsg = r'https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/' # diretório base Github
img_dir_youtube = r'http://img.youtube.com/vi/' # link base para thumbnails de vídeos no YouTube
dirImg = dirBaseLocal + r'imagens/'

with open(md_dir, 'rb') as f:
    lines = f.readlines()

with open(md_dir_out, 'wb') as f:
    for line in lines:
        # substituir todos os links pelo img_dir_git2
        if img_dir_git_dsg in line and "Versão em PDF do manual " not in line:
            # links para os manuais não serão convertidos
            line = line.replace(img_dir_git_dsg, dirBaseLocal)        
        elif img_dir_youtube in line:
            # lembrar de atualizar o repositório com as imagens dos vídeos
            # caso mudem os vídeos!
            line = line.replace(img_dir_youtube, dirImg + 'youtube/')\
            .replace(r'/0', '')
        elif "### " in line and "__" not in line:
            # se um novo subcapítulo for iniciado, a numeração de cabeçalhos do 4º nível
            # deve recomeçar.             
            count = 0
        elif "#### __" in line:
            count += 1
            line = line.replace("#### ", "{}. ".format(count))
        f.write(line)
