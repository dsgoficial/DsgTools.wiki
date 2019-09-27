# -*- coding: utf-8 -*-
"""
/***************************************************************************
 A documentation generator script built specifically for DSGTools.
                                 
 Exports DSGTools GitHub Wiki contents to PDF format.
                             -------------------
        begin                : 2017-09-25
        git sha              : $Format:%H$
        copyright            : (C) 2017 by João P. Esperidião - Cartographic Engineer @ Brazilian Army
        email                : esperidiao.joao@eb.mil.br
 ***************************************************************************/

/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 2 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/
"""

import os
from string import Template
from time import time

# global variables
script_dir = os.path.dirname(os.path.abspath(__file__))
local_base_dir = os.path.join(script_dir, "../")
local_img_dir = os.path.join(local_base_dir, "imagens")
img_base_link = r'https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/'
youtube_base_link = r'http://img.youtube.com/vi/'
output_chapters = {
    1 : "Introdução.md",
    2 : "Requisitos-Mínimos-do-DSGTools.md",
    3 : "Ferramentas-de-Servidor.md",
    4 : "Ferramentas-de-Banco-de-Dados.md",
    5 : "Ferramentas-de-Camadas.md",
    6 : "DSGTools:-Provedor-de-Algoritmos.md",
    7 : "Ferramentas-de-Produção.md",
    8 : "BDGEx.md",
    9 : "Opções.md"
}
DIRETORIO_PNG_BRASAO=os.path.abspath(os.path.join(local_img_dir, "brasao.png"))
DIRETORIO_PNG_DSG=os.path.abspath(os.path.join(local_img_dir, "dsg.png"))
# variables for cover template substituition
GIT_CHANGE_LOG_TITLE = '## Alterações da versão 4.0' # used for changelog ignoring on Home
VERSAO_DSG_TOOLS = '4.0dev'
DATA_EDICAO_MANUAL = '5 de abril de 2019'
LOCAL_EDICAO_MANUAL = 'Brasília-DF'
VERSAO_QGIS_SUPORTE = '3.4'
EQUIPE_EDICAO_MANUAL = 'Cap Philipe \\textbf{BORBA} \\\\1º Ten João P. \\textbf{ESPERIDIÃO}' # '\\' = nova linha - não esquecer de escape
# variables for Introdução.md adaptation
intro_md = "Welcome to the DsgTools wiki!"
intro_pdf = "Este é o manual de uso do plugin DsgTools. Caso queira, todo o conteúdo é " \
            "disponibilizado online por meio do endereço eletrônico [https://github.com/dsgoficial/DsgTools/wiki]" \
            "(https://github.com/dsgoficial/DsgTools/wiki). Abaixo, os links para o PDF atualizado e API do plugin.\n" \
            "_Obs.: neste manual, imagens sem legenda são hiperlinks para vídeos._\n\n"

def unify_markdown(chapters, output=None):
    """
    Unifies all markdown files, in order to a singleton.
    :param chapters: (dict) all markdown files mapped from its order on the output.
    :return: (str) output path.
    """
    output = output or os.path.abspath(
        "./temp_{0}{1}.md".format(hash(time()), hash(time()))
    )
    with open(output, "w+", encoding="utf-8") as out:
        for chapter, md_name in chapters.items():
            chapter_title = md_name.rsplit('.', 1)[0].replace('-', ' ')
            chapter_path = os.path.join(os.path.abspath(local_base_dir), md_name)
            out.write("\n# {title}\n".format(title=chapter_title))
            with open(chapter_path, "r", encoding="utf-8") as input_md:
                if md_name == "Introdução.md":
                    # Introdução.md needs to be adapted to PDF exportation
                    with open(chapter_path, "r", encoding="utf-8") as out_intro:
                        if GIT_CHANGE_LOG_TITLE:
                            home = out_intro.read().replace(intro_md, intro_pdf)\
                                    .split(GIT_CHANGE_LOG_TITLE)[0]
                        else:
                            home = out_intro.read().replace(intro_md, intro_pdf)
                    out.write(
                        "{intro}\n\n{adapt}".format(intro=input_md.read(), adapt=home)
                    )
                else:
                    out.write(input_md.read())
            out.write("\n\n\\pagebreak[1]\n")
            print("Arquivo {f} processado...".format(f=chapter_path))
    return output

def handle_markdown(md_path):
    """
    Conversion has a few issues with some MarkDown commands. This method handles
    these exceptions.
    """
    # deal with markdown ```diff TEXT ``` conversion problems
    with open(md_path, "r", encoding="utf-8") as f:
        md = f.readlines()
    os.remove(md_path)
    with open(md_path, "w+", encoding="utf-8") as f:
        for line in md:
            if r'```diff' in line or '``` diff'in line:
                line = "_"
            elif r'```' in line and len(line) == 4:
                line = "_\n"
            elif "<img src" in line:
                # unable to find a way to resize images in MarkDown and 
                # keep translation algorithm, soltion was to have a "translated"
                # image with its size ready for insertion
                imgPath = line.split("\"")[1].replace(".png", "_.png")
                imgSub = line.split("\"")[4].split(" ]")[0].replace("> ", "")
                link = line.split("](")[1].split(")")[0]
                line = "- [ ![]({1}) {0} ]({2})\n".format(imgSub, imgPath, link)
            f.write(line)

def online_to_local(md):
    """
    Replaces all online links to its local path.
    :param md: (str) Markdown filepath to be treated.
    """
    with open(md, "r", encoding="utf-8") as f:
        lines = f.readlines()
    os.remove(md)
    with open(md, "w+", encoding="utf-8") as f:
        for line in lines:
            # replace GitHub images
            if img_base_link in line and "Versão em PDF do manual " not in line:
                # links para os manuais não serão convertidos
                line = line.replace(img_base_link, local_base_dir) 
            # replace youtube images       
            elif youtube_base_link in line:
                # lembrar de atualizar o repositório com as imagens dos vídeos
                # caso mudem os vídeos!
                line = line\
                    .replace(youtube_base_link, os.path.join(local_img_dir, 'youtube/'))\
                    .replace(r'/0', '')
            elif "### " in line and "__" not in line:
                # chapter enumeration is limited to MarkDown H3        
                count = 1
            elif "#### __" in line:
                line = line.replace("#### ", "{}. ".format(count))
                count += 1
            f.write(line)

def cover_template():
    """
    Reads cover template and sets it with its parameters.
    :return: (str) filled LaTeX template for the cover.
    """
    with open(os.path.join(script_dir, "templates", "full_text.tex"), "r", encoding="utf-8") as f:
        template = Template(f.read())
    return template.safe_substitute(
        VERSAO_DSG_TOOLS=VERSAO_DSG_TOOLS,
        VERSAO_QGIS_SUPORTE=VERSAO_QGIS_SUPORTE,
        EQUIPE_EDICAO_MANUAL=EQUIPE_EDICAO_MANUAL,
        DATA_EDICAO_MANUAL=DATA_EDICAO_MANUAL,
        LOCAL_EDICAO_MANUAL=LOCAL_EDICAO_MANUAL,
        DIRETORIO_PNG_BRASAO=DIRETORIO_PNG_BRASAO,
        DIRETORIO_PNG_DSG=DIRETORIO_PNG_DSG
    )

def latex_template(contents):
    """
    Reads latex template and set it for its initial state.
    :return: (str) LaTeX template contents ready for handling.
    """
    with open(os.path.join(script_dir, "templates", "full_text.tex"), "r", encoding="utf-8") as f:
        template = Template(f.read())
    return template.safe_substitute(
        license_img=os.path.abspath(os.path.join(local_img_dir, "licenca_small.png")),
        cover=cover_template(),
        contents=contents
    )

def handle_images(contents, max_height=None, max_width=None):
    """
    Identifies, resize and fixate ancorate images on template contents.
    :param contents: (str) template contents.
    """
    img_tag = "\includegraphics[max height={h}\\textheight,max width={w}\\textwidth,keepaspectratio]"\
                .format(h=max_height or .38, w=max_width or .8)
    # modify all image tags first and solve the "single" cases later
    contents = contents.replace("\includegraphics", img_tag).replace(r'\begin{figure}', r'\begin{figure}[H]')
    # crests have different proportions
    contents = contents\
        .replace(
            "%s{%s}" % (img_tag, DIRETORIO_PNG_DSG),
            "\includegraphics[width=0.15\\textwidth, keepaspectratio]{%s}" % DIRETORIO_PNG_DSG
        )\
        .replace(
            "%s{%s}" % (img_tag, DIRETORIO_PNG_BRASAO),
            "\includegraphics[width=0.17\\textwidth, keepaspectratio]{%s}" % DIRETORIO_PNG_BRASAO
        )

def markdown_to_latex(input_md, output_latex=None):
    """
    Uses Pandoc to convert markdown to LaTex.
    :param input_md: (str) path to input markdown to be converted.
    :param output_latex: (str) path to output latex file.
    :return: (str) latex contents.
    """
    remove_after = output_latex is None
    output_latex = output_latex or os.path.abspath(
        "./temp_{0}{1}.tex".format(hash(time()), hash(time()))
    )
    os.system("pandoc -f markdown -t latex {inp} -o {out}".format(inp=input_md, out=output_latex))
    with open(output_latex, "r", encoding="utf-8") as t:
        tex = t.read()
    if remove_after:
        os.remove(output_latex)
    return tex

def generate_pdf(output=None):
    """
    Excutes the full process and exports a PDF version of DSGTools GitHub Wiki.
    This method overwrites the output path, if it exists.
    :return: (str) output PDF directory.
    """
    md = unify_markdown(output_chapters)
    online_to_local(md)
    handle_markdown(md)
    template = latex_template(markdown_to_latex(md))
    os.remove(md)
    handle_images(template)
    output = output or os.path.abspath(
        os.path.join(local_base_dir, "manuais", "Manual_DsgTools_v{0}.pdf".format(VERSAO_DSG_TOOLS))
    )
    output_latex = output.replace(".pdf", ".tex")
    if os.path.exists(output_latex):
        os.remove(output_latex)
    with open(output_latex, "w+", encoding="utf-8") as f:
        f.write(template)
    os.system("pdflatex '{f}'".format(f=output_latex))
    os.remove(output_latex)
    return output

if __name__ == "__main__":
    generate_pdf()
