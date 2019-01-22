# -*- coding: utf-8 -*-
import os # , sys

"""
Script geral para a conversão a partir dos arquivos da Wiki do DsgTools.

Este script é a junção, na sequência, dos arquivos 'consolida_mardown.py',
'conver_link2dir.py' e 'markdown2pdf.py'.
Para fins de teste e observação de comportamento, estes arquivos foram
mantidos no git e são atualizados conforme o que consta neste script.

Nota: há o "suporte a GIF", comentado. Caso queira utilizar os GIF no PDF,
descomentar as linhas e adicionar "\usepackage{movie15}" ao preâmbulo do 
LaTeX.

Pré-requisitos:
- pandoc (sudo apt install pandoc)
- LáTeX (recomendado: sudo apt install texlive-full texstudio)
"""

# definição de variáveis globais

# dicionário de capítulos do manual, de forma a possibilitar a correta 
# ordenação dos capítulos 
dict_capt = {
    # 0 : "_Sidebar.md", # ignorada
    0 : "Home.md",
    1 : "Ferramentas-de-Servidor.md",
    2 : "Introdução.md",
    2 : "Requisitos-Mínimos-do-Plugin-DSG-Tools.md",    
    3 : "Catálogo-de-Servidores.md",
    4 : "Ferramentas-de-Banco-de-Dados.md",
    5 : "Ferramentas-de-Camadas.md",
    6 : "BDGEx.md",
    7 : "Ferramentas-de-Produção.md",
    8 : "Ferramentas-para-Imagens.md",
    9 : "Ferramentas-de-Inventário.md",
    10 : "Instalador-de-Modelos-e-Scripts.md",
    11 : "Converter-Banco-de-Dados.md"    
}
## converter links
dirBaseLocal = os.path.dirname(os.path.abspath(__file__)) + '/../' # diretório base local
md_dir = dirBaseLocal + r'scripts_conversao_pdf/out/consolidado.md' # md bruto de saída 
md_dir_out = dirBaseLocal + r'scripts_conversao_pdf/out/Manual_DSG_Tools.md' # md refinado - pronto para o início do bloco de conversão para PDF
img_dir_git_dsg = r'https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/' # diretório base Github
img_dir_youtube = r'http://img.youtube.com/vi/' # link base para thumbnails de vídeos no YouTube
dirImg = dirBaseLocal + r'imagens/'
## converter md-pdf
# markdown_name = sys.argv[1] # caso dê problema de compilação de LáTeX, o script funciona melhor via linha de comando
latex_name = os.path.abspath(md_dir_out).split('.md')[0] + '.tex'
dir_cover = dirBaseLocal + 'scripts_conversao_pdf/cover-template.tex'
#gifDict = dict() # dicionário de .GIF no texto
GIT_CHANGE_LOG_TITLE = '## Alterações da versão 3.2' # se preenchido, removerá o changelog da Intro do PDF
VERSAO_DSG_TOOLS = '3.2'
DATA_EDICAO_MANUAL = '30 de julho de 2018'
LOCAL_EDICAO_MANUAL = 'Brasília-DF'
VERSAO_QGIS_SUPORTE = '2.18'
EQUIPE_EDICAO_MANUAL = 'Cap Luiz Cláudio e 1º Ten Borba \\\\ 1º Ten Esperidião' # '\\' = nova linha - não esquecer de escape

print '\nConsolidação de arquivos Markdown iniciada.\n'

with open(md_dir, 'wb') as out:
    for i in range(1, len(dict_capt)): # pular a Home
        # estruturar os começos de capítulo de acordo com o nome do arquivo
        out.write('\n# %s\n' % dict_capt[i].split('.')[0].replace('-', ' '))
        print 'Juntando arquivo', dict_capt[i].split('.')[0].replace('-', ' ')
        with open(dirBaseLocal + dict_capt[i], 'rb') as f:
            if dict_capt[i] == "Introdução.md":
                # adaptação do texto na Home para a Introdução
                line = """Welcome to the DsgTools wiki!"""
                subs = """Este é o manual de uso do plugin DsgTools. Caso queira, todo o conteúdo é \
disponibilizado online por meio do endereço eletrônico [https://github.com/dsgoficial/DsgTools/wiki]\
(https://github.com/dsgoficial/DsgTools/wiki). Abaixo, os links para o PDF atualizado e API do plugin.\n
_Obs.: neste manual, imagens sem legenda são hiperlinks para vídeos._\n\n 
"""
                with open(dirBaseLocal + dict_capt[0], 'rb') as fi:
                    if GIT_CHANGE_LOG_TITLE:
                        home = fi.read().replace(line, subs).split(GIT_CHANGE_LOG_TITLE)[0]
                    else:
                        home = fi.read().replace(line, subs)
                # Intro do PDF contém um texto alterado da Home
                lines = f.read() + "\n\n" + home
                out.write(lines)    
            else:
                out.write(f.read())
        out.write('\n\n\\pagebreak[1]\n') # deve-se respeitar as linhas puladas

print '\nConsolidação de arquivos Markdown concluída!\n'

print '\nConversão de links para endereços locais iniciada.\n'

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

print '\nConversão de links para endereços locais concluída!\n'

print '\nConversão de Markdown para PDF iniciada.\n'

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
                \usepackage{longtable}
                \usepackage{booktabs}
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
        r'\begin{figure}', r'\begin{figure}[H]').replace('DIRETORIO_PNG_LICENSE', dirImg + 'licenca_small.png'))

if " " in latex_name:
    latex_name = latex_name.replace(" ", "\ ")

os.system("pdflatex %s" % (latex_name))
pdf = latex_name.replace('.tex', '.pdf')
print '\nConversão de Markdown para PDF concluída!\nArquivo .PDF criado em {}!'.format(os.path.abspath(pdf))
