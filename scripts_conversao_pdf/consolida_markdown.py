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
