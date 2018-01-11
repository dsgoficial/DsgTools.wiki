dir_md = '/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/'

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



for i in range(1, len(dict_capt)): # pular a sidebar
    with open(dir_md + dict_capt[i], 'rb') as f:
        file = f.readlines()
        with open(dir_md + dict_capt[i], 'wb') as g:
            for line in file:
                if "lcoandrade" in line:
                    line = line.replace("lcoandrade", "dsgoficial")
                    print line
                g.write(line)