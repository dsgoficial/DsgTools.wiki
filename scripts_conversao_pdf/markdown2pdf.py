# -*- coding: utf-8 -*-

import os, sys

# markdown_name = sys.argv[1]
markdown_name = '/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/scripts_conversao_pdf/out/Manual_DSG_Tools.md'
name = markdown_name.split(".")[0]
latex_name = name + ".tex"
dir_cover = './cover-template.tex'
# local base directory for images
dirImg = '/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/'
# local base directory for images as is on cover template file
dirImgCover = '/home/proc/Documentos/projetos/DsgTools-master/testes_wiki2pdf/imagens/'
gifDict = dict()
i = 1

# deal with markdown ```diff TEXT ``` conversion problems
with open(md_dir_out, 'rb') as f:
    md = f.readlines()
with open(md_dir_out, 'wb') as f:
	for line in md:
		if r'```diff' in line or '``` diff'in line:
			line = "_"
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
		elif ".gif" in line:
			# converting .GIF to video type
			dirGif = line.split("](")[1].split(")")[0].replace(")", "").replace("\n", "")
			if i < 10:
				line = 'GIF-DICT-0{}'.format(i)
			else:
				line = 'GIF-DICT-{}'.format(i)
			gifDict[line] = r'\includemovie{1cm}{1cm}{' + dirGif + r'}'
			line += "\n\n"
			i += 1
		f.write(line)

os.system("pandoc -f markdown -t latex %s -o %s" % (md_dir_out, latex_name))

with open(latex_name, "r") as latex_file:
	latex_content = latex_file.read()
with open(dir_cover, 'r') as f:
	# parametrizar informações da capa
    cover = f.read().replace('DIRETORIO_PNG_BRASAO', dirImg + 'brasao.png').replace('DIRETORIO_PNG_DSG', dirImg + 'dsg.png').\
    replace('VERSAO_DSG_TOOLS', VERSAO_DSG_TOOLS).replace('DATA_EDICAO_MANUAL', DATA_EDICAO_MANUAL).\
    replace('LOCAL_EDICAO_MANUAL', LOCAL_EDICAO_MANUAL).replace('VERSAO_QGIS_SUPORTE', VERSAO_QGIS_SUPORTE).\
    replace('EQUIPE_EDICAO_MANUAL', EQUIPE_EDICAO_MANUAL)

latex_content = """
                \documentclass[a4paper,12pt,parskip=full]{scrartcl}
                \usepackage{setspace}
                \usepackage{graphicx}
                \def\\tightlist{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
                \usepackage{float}
                \usepackage{movie15}
                \usepackage[utf8x]{inputenc}
                \setlength{\parskip}{0.81em}
                \setlength{\parindent}{4em}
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

# settar .gif animado como vídeo 
for key in gifDict.keys():
	print key, gifDict[key]
	latex_content = latex_content.replace(key, gifDict[key])

# abaixo, o código serve para limitar o tamanho da imagem na página
# de modo que evite que fiquem imagens ocupando páginas. As imagens
# são tornadas estáticas, ou seja, a posição delas não mais varia de
# acordo com o texto. Um dos replace é pra garantir que as imagens 
# da capa mantenham os temanhos desejados.
with open(latex_name, "w") as latex_file: 
	latex_file.write(latex_content.replace('\includegraphics', \
        r'\includegraphics[max height=0.38\textheight,max width=0.8\textwidth,keepaspectratio]').replace(\
        r'\includegraphics[max height=0.38\textheight,max width=0.8\textwidth,keepaspectratio]{'+ dirImg +r'dsg.png}', \
        r'\includegraphics[width=0.15\textwidth, keepaspectratio]{'+ dirImg +r'dsg.png}').replace(\
        r'\includegraphics[max height=0.38\textheight,max width=0.8\textwidth,keepaspectratio]{'+ dirImg +r'brasao.png}', \
        r'\includegraphics[width=0.17\textwidth, keepaspectratio]{'+ dirImg +r'brasao.png}').replace(\
        r'\begin{figure}[htbp]', r'\begin{figure}[H]'))

os.system("pdflatex %s" % (latex_name))
pdf = latex_name.replace('.tex', '.pdf')
print '\nConversão de Markdown para PDF concluída!\nArquivo .PDF criado em {}!'.format(os.path.abspath(pdf)) 
