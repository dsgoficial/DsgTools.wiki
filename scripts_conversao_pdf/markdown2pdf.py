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
		f.write(line)

os.system("pandoc -f markdown -t latex %s -o %s" % (markdown_name, latex_name))

with open(latex_name, 'rb') as f:
	latex = f.readlines()
with open(latex_name, 'wb') as f:
	for line in latex:
		if "<img src" in line:
			imgPath = line.split("\"")[1]
			imgSub = line.split("\"")[4].split(" ]")[0].replace("> ", "")
			line = r'\includegraphics[width=0.08\textwidth, keepaspectratio]{'+ imgPath + r'}'
			print line
		f.write(line)

with open(latex_name, "r") as latex_file:
	latex_content = latex_file.read()

with open(dir_cover, 'r') as f:
	cover = f.read()

latex_content = """
                \documentclass[a4paper,12pt,parskip=full]{scrartcl}
                \usepackage{setspace}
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
