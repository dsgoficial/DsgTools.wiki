# -*- coding: utf-8 -*-

import os # , sys

dirBaseLocal = os.path.dirname(os.path.abspath(__file__)) + "/../" # diretório base local
md_dir = dirBaseLocal + r'scripts_conversao_pdf/out/consolidado.md' # md bruto de saída 
md_dir_out = dirBaseLocal + r'scripts_conversao_pdf/out/Manual_DSG_Tools.md' # md refinado - pronto para o início do bloco de conversão para PDF
img_dir_git_dsg = r'https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/' # diretório base Github
img_dir_youtube = r'http://img.youtube.com/vi/' # link base para thumbnails de vídeos no YouTube
dirImg = dirBaseLocal + r'imagens/'
## converter md-pdf
# markdown_name = sys.argv[1] # caso dê problema de compilação de LáTeX, o script funciona melhor via linha de comando
latex_name = md_dir_out.split(".md")[0] + ".tex"
dir_cover = dirBaseLocal + 'scripts_conversao_pdf/cover-template.tex'
#gifDict = dict() # dicionário de .GIF no texto
VERSAO_DSG_TOOLS = '3.1'
DATA_EDICAO_MANUAL = '5 de fevereiro de 2018'
LOCAL_EDICAO_MANUAL = 'Brasília-DF'
VERSAO_QGIS_SUPORTE = '3.0'
EQUIPE_EDICAO_MANUAL = 'Cap Luiz Cláudio, 1º Ten Borba \\\\ 1º Ten Esperidião e 2º Sgt Wallace' # '\\' = nova linha

# deal with markdown ```diff TEXT ``` conversion problems
with open(md_dir_out, 'rb') as f:
    md = f.readlines()
with open(md_dir_out, 'wb') as f:
	#gifNumber = 1 # iniciar a contagem de .GIF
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
		#elif ".gif" in line:
	    #    # converting .GIF to video type
		#	dirGif = line.split("](")[1].split(")")[0].replace(")", "").replace("\n", "")
		#	if gifNumber < 10:
		#		line = 'GIF-DICT-0{}'.format(gifNumber)
		#	else:
		#		line = 'GIF-DICT-{}'.format(gifNumber)
		#	gifDict[line] = r'\includemovie{1cm}{1cm}{' + dirGif + r'}'
		#	line += "\n\n"
		#	gifNumber += 1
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
                \usepackage{fancyhdr}
                \\fancypagestyle{alim}{\\fancyhf{}\\renewcommand{\headrulewidth}{0pt}\\fancyfoot[R]{
                    \href{http://creativecommons.org/licenses/by-nc-sa/4.0/}{\includegraphics{DIRETORIO_PNG_LICENSE}}
                }}
                \usepackage{float}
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
#for key in gifDict.keys():
#	latex_content = latex_content.replace(key, gifDict[key])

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
        r'\begin{figure}[htbp]', r'\begin{figure}[H]').replace('DIRETORIO_PNG_LICENSE', dirImg + 'licenca_small.png'))

if " " in latex_name:
    latex_name = latex_name.replace(" ", "\ ")

os.system("pdflatex %s" % (latex_name))
pdf = latex_name.replace('.tex', '.pdf')
print '\nConversão de Markdown para PDF concluída!\nArquivo .PDF criado em {}!'.format(os.path.abspath(pdf))
