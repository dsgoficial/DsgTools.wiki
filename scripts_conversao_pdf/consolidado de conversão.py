# -*- coding: utf-8 -*-

"""
    Consolidar todos os Markdown em um
    único arquivo.
"""


dir_md = '../'

dict_capt = {
    0 : "_Sidebar.md",
    1 : "Home.md",
    2 : "Introdução.md",
    3 : "Catálogo-de-Servidores.md",
    4 : "Ferramentas-de-Banco-de-Dados.md",
    5 : "Ferramentas-de-Camadas.md",
    6 : "BDGEx.md",
    7 : "Ferramentas-de-Produção.md",
    8 : "Ferramentas-Militares-do-DSG-Tools.md",
    9 : "Ferramentas-para-Imagens.md",
    10 : "Ferramentas-de-Inventário.md",
    11 : "Instalador-de-Modelos-e-Scripts.md",
    12 : "Converter-Banco-de-Dados.md",
    13 : "Requisitos-Mínimos-do-Plugin-DSG-Tools.md"
}   

with open('./out/consolidado.md', 'wb') as out:      
    for i in range(1, len(dict_capt)): # pular a sidebar
        # estruturar os começos de capítulo de acordo com o nome do arquivo
        out.write('\n# %s\n' % dict_capt[i].split('.')[0].replace('-', ' '))
        print 'Juntando arquivo', dict_capt[i].split('.')[0].replace('-', ' ')
        with open(dir_md + dict_capt[i], 'rb') as f:
            if dict_capt[i] == "Home.md":
                line = """Welcome to the DsgTools wiki!"""
                subs = """Este é o manual de uso do plugin DsgTools. Caso queira, todo o conteúdo é \
disponibilizado online por meio do endereço eletrônico [https://github.com/dsgoficial/DsgTools/wiki](https://github.com/dsgoficial/DsgTools/wiki).\n
_Obs.: neste manual, imagens sem legenda são hiperlinks para vídeos._\n\n 
Abaixo, os links para o PDF atualizado e API do plugin.\n"""
                lines = f.read().replace(line, subs)
                out.write(lines)           
            else:
                out.write(f.read())
        out.write('\n\n\\pagebreak[1]\n') # deve-se respeitar as linhas puladas
    print 'Arquivo consolidado gerado na pasta \'out.\''


# -*- coding: utf-8 -*-

"""

"""

md_dir = r'./out/consolidado.md'
md_dir_out = r'./out/Manual_DSG_Tools.md'
img_dir_git_dsg = r'https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/'
img_dir_youtube = r'http://img.youtube.com/vi/'
dirImg = r'/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/' # diretório local de imgs

with open(md_dir, 'rb') as f:
    lines = f.readlines()

with open(md_dir_out, 'wb') as f:
    for line in lines:
        # substituir todos os links pelo img_dir_git2
        if img_dir_git_dsg in line:
            line = line.replace(img_dir_git_dsg, dirImg)
        
        elif img_dir_youtube in line:
            # lembrar de atualizar o repositório com as imagens dos vídeos
            # caso mudem os vídeos!
            line = line.replace(img_dir_youtube, dirImg + 'youtube/')\
            .replace(r'/0', '')
        f.write(line)


# -*- coding: utf-8 -*-

import os, sys

markdown_name = sys.argv[1]
name = markdown_name.split(".")[0]
latex_name = name + ".tex"
dir_cover = './cover-template.tex'
# local base directory for images
dirImg = '/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/'
# local base directory for images as is on cover template file
dirImgCover = '/home/proc/Documentos/projetos/DsgTools-master/testes_wiki2pdf/imagens/'


# deal with markdown ```diff TEXT ``` conversion problems
with open(markdown_name, 'rb') as f:
    md = f.readlines()
with open(markdown_name, 'wb') as f:
	for line in md:
		if r'```diff' in line or '``` diff'in line:
			line = "_"
			print line
		elif r'```' in line and len(line) == 4:
			line = "_\n"
		elif "<img src" in line:
            # to translate html tag used to resize a couple of images
			# notice that the images MUST be in the right size as there
			# is no markdown exclusive solution for image resizing. 
			imgPath = line.split("\"")[1].replace(".png", "_.png")
			imgSub = line.split("\"")[4].split(" ]")[0].replace("> ", "")
			link = line.split("](")[1].split(")")[0]
			line = "- [ ![]({1}) {0} ]({2})\n".format(imgSub, imgPath, link)
			print line
		f.write(line)

os.system("pandoc -f markdown -t latex %s -o %s" % (markdown_name, latex_name))

with open(latex_name, "r") as latex_file:
	latex_content = latex_file.read()
with open(dir_cover, 'r') as f:
	cover = f.read()

latex_content = """
                \documentclass[a4paper,12pt,parskip=full]{scrartcl}
                \usepackage{setspace}
                {\setstretch{0.70}}
                \usepackage{graphicx}
                \usepackage{float}
                \usepackage[utf8]{inputenc}
                \usepackage{bookmark}
                \usepackage[export]{adjustbox}
                \usepackage{hyperref}
                \hypersetup{
                        colorlinks,
                        citecolor=red,
                        filecolor=green,
                        linkcolor=black,
                        urlcolor=blue
}
                \doublespacing
                \\renewcommand{\contentsname}{Conteúdo}
                \\renewcommand{\\figurename}{Fig.}
                \\begin{document}
                %s
                \\tableofcontents
                \\newpage
                %s
                \end{document}
                """ % (cover, latex_content)

# abaixo, o código serve para limitar o tamanho da imagem na página
# de modo que evite que fiquem imagens ocupando páginas. As imagens
# são tornadas estáticas, ou seja, a posição delas não mais varia de
# acordo com o texto. Um dos replace é pra garantir que as imagens 
# da capa mantenham os temanhos desejados.
with open(latex_name, "w") as latex_file: 
	latex_file.write(latex_content.replace('\includegraphics', \
        r'\includegraphics[max height=0.38\textheight,max width=0.8\textwidth,keepaspectratio]').replace(\
        r'\includegraphics[max height=0.38\textheight,max width=0.8\textwidth,keepaspectratio]{'+ dirImgCover +r'dsg.png}', \
        r'\includegraphics[width=0.15\textwidth, keepaspectratio]{'+ dirImg +r'dsg.png}').replace(\
        r'\includegraphics[max height=0.38\textheight,max width=0.8\textwidth,keepaspectratio]{'+ dirImgCover +r'brasao.png}', \
        r'\includegraphics[width=0.17\textwidth, keepaspectratio]{'+ dirImg +r'brasao.png}').replace(\
        r'\begin{figure}[htbp]', r'\begin{figure}[H]'))

os.system("pdflatex %s" % (latex_name))