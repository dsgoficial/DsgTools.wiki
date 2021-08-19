[Manual do DSGTools em PDF (v3.0.8)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.0.8.pdf)

[Manual do DSGTools em PDF (v3.1)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.1.pdf)

[Manual do DSGTools em PDF (v3.2)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.2.pdf)

[Versão em PDF do manual da versão em desenvolvimento (v4.0dev)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/scripts_conversao_pdf/Manual_DSG_Tools.pdf)

[API do DSGTools (para desenvolvedores)](https://dsgoficial.github.io/DSGTools-api/doc/index.html)

## Alterações da versão 4.2

Entre uma série de mudanças de versões do QGIS, o DSGTools se modernizou e acompanhou as atualizações do _software_ por meio de correções de _bugs_, melhorias de desempenho e experiência de usuário além de algumas novas ferramentas.

O DSGTools 4.2 é desenvolvido para a versão LTR atual do QGIS, a QGIS 3.16.9 - A Coruña, embora funcione com outras versões do QGIS.

## Lançamentos 

## [Provedor de Algoritmos do DSGTools no QGIS](https://github.com/dsgoficial/DsgTools/wiki/DSGTools-Provedor-de-Algoritmos)

Além da manutenção de algoritmos já existentes, foram adicionados alguns outros, conforme apresentados a seguir.

Obs.: o algoritmo `Identify Contour Line Out of Threshold` foi removido, uma vez que será englobado por outro processo, o `Identify Terrain Model Errors (Identificar erros de modelagem do terreno)`.

Obs. 2: o algoritmo `Topological Douglas Peucker Simplification` foi renomeado para `Topological Douglas Peucker Area Simplification` uma vez que era exclusivo para camadas de polígonos.

**1. Enforce attribute rules**

Nome traduzido proposto: `Aplicar regras de atributos`

Este algoritmo provê uma interface de modo que o usuário consiga verificar se uma camada respeita um conjunto de regras para o preenchimento correto de atributos ou conjunto de atributos.

Criando as regras

![gif de exemplo de funcionamento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_wrong_set_of_attributes.gif)

Importando as regras

![gif de exemplo de funcionamento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_wrong_set_of_attributes_2.gif)

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

| Parâmetro                      |              Tipo               | Opcional | Descrição                                                                                                    |
| ------------------------------ | :-----------------------------: | :------: | ------------------------------------------------------------------------------------------------------------ |
| Description                    |              Text               |   Não    | Descrição da regra a ser aplicada ao atributo.                                                               |
| Layer and field                |         Camada vetorial         |   Não    | Camada referência sob a qual será aplicada a regra de atributo.                                              |
| Expression                     |              Text               |   Não    | Expressão no formato QgsExpression que será aplicada ao atributo em questão.                                 |
| Error type                     |         Lista de opções         |   Não    | Tipo do erro a ser atribuído à feição no arquivo de flags.                                                   |
| Color                          | Named color/HTML color notation |   Não    | Cor que será aplicada ao atributo na tabela de atributos da camada em questão.                               |
| Process only selected features |             Bolean              |   Sim    | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.           |
| Point Flags                    |         Camada Vetorial         |   Sim    | Camada que receberá as _flags_ de primitiva do tipo ponto observada por quaisquer das regras preenchidas.    |
| Linestring Flags               |         Camada Vetorial         |   Sim    | Camada que receberá as _flags_ de primitiva do tipo linha observada por quaisquer das regras preenchidas.    |
| Polygon Flags                  |         Camada Vetorial         |   Sim    | Camada que receberá as _flags_ de primitiva do tipo polígono observada por quaisquer das regras preenchidas. |


**1. Identify polygon slivers**

Nome traduzido proposto: `Aplicar regras de atributos`

Este algoritmo provê uma interface de modo que o usuário consiga verificar se uma camada respeita um conjunto de regras para o preenchimento correto de atributos ou conjunto de atributos.  

![gif de exemplo de funcionamento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_polygon_slivers.gif)

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:  

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Polygons to be checked | Camada vetorial | Não | Camada de polígonos a ser verificada.
Process only selected features |    Booleano     |   Sim    | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Ignore empty and invalid geometries |    Booleano     |   Sim    | Indica se o algoritmo deve ignorar geometrias vazias ou inválidas.
Tolerance area-perimeter ratio | Real | Não | Camada de saída que irá conter as molduras geradas.

