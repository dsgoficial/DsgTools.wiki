# -*- coding: utf-8 -*-

"""

"""

md_dir = r'./out/consolidado.md'
md_dir_out = r'./out/Manual_DSG_Tools.md'
img_dir_git_dsg = r'https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/'
img_dir_youtube = r'http://img.youtube.com/vi/'
img_dir_local = r'/home/proc/Documentos/projetos/DsgTools-master/testes_wiki2pdf/imagens/' # diretório local de imgs

with open(md_dir, 'rb') as f:
    lines = f.readlines()

with open(md_dir_out, 'wb') as f:
    for line in lines:
        # substituir todos os links pelo img_dir_git2
        if img_dir_git_dsg in line:
            line = line.replace(img_dir_git_dsg, img_dir_local)
        
        elif img_dir_youtube in line:
            # lembrar de atualizar o repositório com as imagens dos vídeos
            # caso mudem os vídeos!
            line = line.replace(img_dir_youtube, img_dir_local + 'youtube/')\
            .replace(r'/0', '')
        f.write(line)
