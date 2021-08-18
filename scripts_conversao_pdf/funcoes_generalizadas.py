import os
from string import Template
from time import time

# Values that cannot be in a json or its more easy to configure if its here
# than if its in the middle of the code
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__)) 
OUT_DIR = os.path.join(SCRIPT_DIR, "out")
LOCAL_BASE_DIR = os.path.join(SCRIPT_DIR, "../")
LOCAL_IMG_DIR = os.path.join(LOCAL_BASE_DIR, "imagens")
DIRETORIO_PNG = os.path.join(LOCAL_IMG_DIR, 'dsg.png')

# Values that can be in a json
OUTPUT_CHAPTERS = [
    "Introdução.md",
    # "Home.md",
    "Requisitos-Mínimos-do-DSGTools.md",
    "Ferramentas-de-Servidor.md", 
    "Ferramentas-de-Banco-de-Dados.md",
    "Ferramentas-de-Camadas.md",
    "DSGTools-Provedor-de-Algoritmos.md",
    "Ferramentas-de-Produção.md",
    "BDGEx.md",
    "Opções.md"
] #"Referencias.md"
IMG_BASE_DIR = r'https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/'
YOUTUBE_BASE_DIR = r'http://img.youtube.com/vi/'
# used for changelog ignoring on Home

GIT_CHANGE_LOG_TITLE = "## Alterações da versão 4.1"
VERSAO_DSG_TOOLS = '4.2'
DATA_EDICAO_MANUAL = '18 de agosto de 2021'
LOCAL_EDICAO_MANUAL = 'Brasília-DF'
VERSAO_QGIS_SUPORTE = '3.16'
EQUIPE_EDICAO_MANUAL = '1º Ten João P. \\textbf{ESPERIDIÃO} \\\\1º Ten Leonardo F. \\textbf{PESSANHA} \\\\1º Sgt Francisco A. \\textbf{CAMELLO} Neto ' # '\\' = nova linha - não esquecer de escape


keywords_dict = {"VERSAO_DSG_TOOLS": VERSAO_DSG_TOOLS,
        "VERSAO_QGIS_SUPORTE": VERSAO_QGIS_SUPORTE,
        "EQUIPE_EDICAO_MANUAL": EQUIPE_EDICAO_MANUAL,
        "DATA_EDICAO_MANUAL": DATA_EDICAO_MANUAL,
        "LOCAL_EDICAO_MANUAL": LOCAL_EDICAO_MANUAL,
        "DIRETORIO_DSG": DIRETORIO_PNG
        }

class Document:
    """
    This script uses a lot of read, write and open functions.
    This object tries to facilitate maintenance of the code and its readability
    """

    def __init__(self, path):
        """
        This object have one attribute, the path of the file
        :param path: (str) the path to the file
        """
        self.path = path

    def read(self):
        """
        Read the content and return it.
        :return: (str) The content itself
        """
        path = self.path
        if isinstance(path, str):
            try:
                with open(path, 'r') as doc:
                    data = doc.read()
            except BaseException:
                raise AttributeError("File dont exist")
        else:
            raise TypeError("Path is not a string")
        return data

    def readlines(self):
        """
        A diferent type to read, which returns a list of lines
        :return: (list) list of lines
        """
        path = self.path
        if isinstance(path, str):
            try:
                with open(path, 'r') as doc:
                    data = doc.readlines()
            except BaseException:
                raise AttributeError("File dont exist")
        else:
            raise TypeError("Path is not a string")
        return data

    def write_over(self, data):
        """
        It writes over the self.path file with new data
        :param data: (str) the new content of the file
        """
        output_path = self.path
        if isinstance(output_path, str):
            # it is needed?
            if os.path.exists(output_path):
                os.remove(output_path)
            with open(output_path, 'w') as file:
                file.write(data)
        else:
            raise TypeError("Path is not a string")

    def remove(self):
        """
        Removes the self.path file if its exists
        """
        if os.path.exists(self.path):
            os.remove(self.path)

    def write_add(self, data):
        """
        Append new content to the file
        """
        output_path = self.path
        if isinstance(output_path, str):
            with open(output_path, 'a') as file:
                file.write(data)
        else:
            raise TypeError("Path is not a string")

    def substitute_path(self, new_path):
        """
        Through the script, it beggins with a temp file and then
        moves to the true name of the file. 
        This method erase the 
        former file and transfer the content to the new name file
        :param new_path: the new path of the file
        """
        data = self.read()
        self.remove()
        self.path = new_path
        self.write_over(data)

def unify_markdown(chapters):
    """
    Unifies all markdown files. Can generate an temp output
    :param chapters: (list) the name of the markdown files ordered.
    :param output: (str) output path.
    :return output: (str) path of the file
    """
    # Standards:
    # Name of the chapters: spaces are -, no .
    # All the files must be in the Base Dir
    output = os.path.abspath("./temp_{0}.md".format(hash(time())))
    out = Document(output)
    out.remove()
    out.write_over(' ')
    for md_name in chapters:
        chapter_title = md_name.rsplit('.', 1)[0].replace('-', ' ')
        chapter_path = os.path.join(os.path.abspath(LOCAL_BASE_DIR), md_name)
        content = Document(chapter_path).read()
        out.write_add("\n# {title}\n".format(title=chapter_title))
        if md_name == "Home.md":
            if GIT_CHANGE_LOG_TITLE:
                content = content.split(GIT_CHANGE_LOG_TITLE)[0]
        out.write_add(content)
        out.write_add("\n\n\\pagebreak[1]\n")
    return output


def handle_markdown(md_path):
    """
    Conversion has a few issues with some MarkDown commands.This method handles
    these exceptions.
    """
    doc = Document(md_path)
    lines = doc.readlines()
    doc.remove()
    for line in lines:
        # deal with markdown ```diff TEXT ``` conversion problems
        if r"```diff" in line or "``` diff" in line:
            line = "_"
        elif r"```" in line and len(line) == 4:
            line = "_\n"
        # chapter enumeration is limited to MarkDown H3
        elif "### " in line and "__" not in line:
            count = 1
        elif "#### __" in line:
            line = line.replace("#### ", "{}. ".format(count))
            count += 1
        # unable to find a way to resize images in MarkDown and
        # keep translation algorithm, solution was to have a "translated"
        # image with its size ready for insertion
        elif "<img src" in line:
            imgPath = line.split("\"")[1].replace(".png", "_.png")
            imgSub = line.split("\"")[4].split(" ]")[0].replace("> ", "")
            link = line.split("](")[1].split(")")[0]
            line = "- [ ![]({1}) {0} ]({2})\n".format(imgSub, imgPath, link)
        doc.write_add(line)


def online_to_local(md):
    """
    Replaces all online links to its local path, except pdfs.
    :param md: (str) Markdown filepath to be treated.
    """
    doc = Document(md)
    lines = doc.readlines()
    doc.remove()
    for line in lines:
        # replace GitHub images. Dont think its needed the PDF exception
        if IMG_BASE_DIR in line and "PDF" not in line:
            line = line.replace(IMG_BASE_DIR, LOCAL_BASE_DIR)
        # replace youtube images
        elif YOUTUBE_BASE_DIR in line:
            # Standard: the name of the images is the same of the videos,
            # minus 0.jpg
            # Must atualize the image archive everytime.
            line = line\
                .replace(YOUTUBE_BASE_DIR, 
                        os.path.join(LOCAL_IMG_DIR, 'youtube/'))\
                .replace(r'/0', '')
        doc.write_add(line)


def cover_template(tex, keywords=keywords_dict):
    """
    Reads cover template, sets it with the keywords parameters
    and apply it to the tex file
    :param tex: (str) path to tex file
    :param keywords: (dict) dictionary with keywords to replace
    :return: (str) filled LaTeX content.
    """
    template = Document(os.path.join(SCRIPT_DIR, "cover-template.tex")).read()
    for key in keywords.keys():
        template = template.replace(key, keywords[key])
    doc = Document(tex)
    text = doc.read()
    template = template.replace("CONTENTS", text)
    doc.write_over(template)
    return template


def handle_images(tex, max_height=None, max_width=None):
    """
    Identifies, resize and fixate ancorate images on template contents.
    :param tex: (str) Tex file which will be fixated.
    """
    doc = Document(tex)
    contents = doc.read()
    img_tag = "\includegraphics[max height={h}".format(h=max_height or .38)\
        + "\\textheight,max width={w}\\textwidth,keepaspectratio]{char}"\
        .format(w=max_width or .8, char= "{")
    contents = contents.replace(
        "\includegraphics{}".format('{'),img_tag)\
        .replace(r'\begin{figure}',r'\begin{figure}[H]')
    doc.write_over(contents)


def markdown_to_latex(md, output_latex=None):
    """
    Uses Pandoc to convert markdown to LaTex.
    :param md: (str) path to input markdown to be converted.
    :param output_latex: (str) path to output latex file.
    :return: (str) latex path.
    """
    output_latex = output_latex or md.replace(".md", ".tex")
    bibliography = os.path.join(SCRIPT_DIR,
                    "bibliografia/bibliografia_template.bib")
    os.system("pandoc --filter pandoc-citeproc " 
        "--bibliography={paper} -f markdown -t latex {inp} -o {out}".format(
        inp=md, out=output_latex, paper=bibliography))
    Document(md).remove()
    return output_latex


def latex_to_pdf(latex_path, output=None):
    """
    Uses pdflatex to convert latex to PDF.
    This method overwrites the output path, if it exists.
    :return: (str) output PDF path.
    """
    output2 = os.path.join(OUT_DIR, output) or latex_path.replace(".tex", ".pdf")
    tex = Document(latex_path)
    new_name_tex = output2.replace(".pdf", ".tex")
    tex.substitute_path(new_name_tex)
    Document(output2).remove()
    os.system("pdflatex '{f}'".format(f=new_name_tex))
    os.system("mv {out} {dir}".format(out = output, dir = OUT_DIR))
    return output2

# its unusable since it doesn't handle with the errors of translations
def markdown_to_pdf(md, output):
    """
    """
    template = markdown_to_latex(md)
    output_latex = output.replace(".pdf", ".tex")
    tex = Document(output_latex)
    tex.write_over(template)
    os.system("pdflatex '{f}'".format(f=output_latex))
    tex.remove()
    return output


if __name__ == "__main__":
    md = unify_markdown(OUTPUT_CHAPTERS)
    handle_markdown(md)
    online_to_local(md)
    tex = markdown_to_latex(md)
    cover_template(tex) 
    handle_images(tex)
    latex_to_pdf(tex, f"Manual_DSGTools_v{VERSAO_DSG_TOOLS}.pdf")
