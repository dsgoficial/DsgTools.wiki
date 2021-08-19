[Manual do DSGTools em PDF (v3.0.8)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.0.8.pdf)

[Manual do DSGTools em PDF (v3.1)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.1.pdf)

[Manual do DSGTools em PDF (v3.2)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.2.pdf)

[Manual do DSGTools em PDF (v4.2)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DSGTools_v4.2.pdf)

[API do DSGTools (para desenvolvedores)](https://dsgoficial.github.io/DSGTools-api/doc/index.html)

## Alterações da versão 4.2

Entre uma série de mudanças de versões do QGIS, o DSGTools se modernizou e acompanhou as atualizações do _software_ por meio de correções de _bugs_, melhorias de desempenho e experiência de usuário além de algumas novas ferramentas.

O DSGTools 4.2 é desenvolvido para a versão LTR atual do QGIS, a QGIS 3.16.9 - Hannover, embora funcione com outras versões do QGIS.

## Lançamentos 

## [Provedor de Algoritmos do DSGTools no QGIS](https://github.com/dsgoficial/DsgTools/wiki/DSGTools-Provedor-de-Algoritmos)

Além da manutenção de algoritmos já existentes, foram adicionados alguns outros, conforme apresentados a seguir.


**1. Enforce attribute rules**

Nome traduzido proposto: `Aplicar regras de atributos`

Este algoritmo provê uma interface de modo que o usuário consiga verificar se uma camada respeita um conjunto de regras para o preenchimento correto de atributos ou conjunto de atributos.

Criando as regras

![gif de exemplo de funcionamento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_wrong_set_of_attributes.gif)

Importando as regras

![gif de exemplo de funcionamento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_wrong_set_of_attributes_2.gif)

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

| Parâmetro        |              Tipo               | Opcional | Descrição                                                                                                    |
| ---------------- | :-----------------------------: | :------: | ------------------------------------------------------------------------------------------------------------ |
| Description      |              Text               |   Não    | Descrição da regra a ser aplicada ao atributo.                                                               |
| Layer and field  |    Camada vetorial/atributo     |   Não    | Camada referência sob a qual será aplicada a regra de atributo.                                              |
| Expression       |              Text               |   Não    | Expressão no formato QgsExpression que será aplicada ao atributo em questão.                                 |
| Error type       |         Lista de opções         |   Não    | Tipo do erro a ser atribuído à feição no arquivo de flags.                                                   |
| Color            | Named color/HTML color notation |   Não    | Cor que será aplicada ao atributo na tabela de atributos da camada em questão.                               |
| Point Flags      |         Camada Vetorial         |   Sim    | Camada que receberá as _flags_ de primitiva do tipo ponto observada por quaisquer das regras preenchidas.    |
| Linestring Flags |         Camada Vetorial         |   Sim    | Camada que receberá as _flags_ de primitiva do tipo linha observada por quaisquer das regras preenchidas.    |
| Polygon Flags    |         Camada Vetorial         |   Sim    | Camada que receberá as _flags_ de primitiva do tipo polígono observada por quaisquer das regras preenchidas. |


**2. Identify polygon slivers**

Nome traduzido proposto: `Identificar polígonos alongados`

Processo que busca por polígonos cuja proporção entre área e perímetro sejam menores que uma determinada proporção, de modo a identificar polígonos cuja feição é muito alongada.

Importante considerar o fato de que áreas crescem em razão quadrática, ao passo que o perímetro é uma medida linear, de modo que este efeito é melhor percebido em polígonos maiores.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:  

![gif de exemplo de funcionamento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_polygon_slivers.gif)

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

| Parâmetro                              |            Tipo            | Opcional | Descrição                                                                                                                                                                                                            |
| -------------------------------------- | :------------------------: | :------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Polígonos a serem verificados          | Lista de camadas vetoriais |   Não    | Camadas que serão processadas em busca de polígonos considerados alongados.                                                                                                                                          |
| Processar apenas feições selecionadas  |          Booleano          |   Não    | Indica se o algoritmo deve ser executado apenas para as feições selecionadas das camadas de entrada.                                                                                                                 |
| Ignorar geometrias vazias e inválidas  |          Booleano          |   Não    | Indica se o algoritmo deve desconsiderar feições cuja geometria seja inválida ou vazia. Caso não se ignore e exista uma feição deste tipo, o algoritmo encerrará com erro.                                           |
| Tolerância para a razão área-perímetro |            Real            |   Não    | Valor mínimo (inclusive) tolerável para a razão entre área e perímetro de uma feição de modo que esta feição seja considerada OK. Caso a razão seja inferior a este valor, o polígono será apontado como uma _flag_. |
| Identificar polígonos alongados flags  |      Camada vetorial       |   Sim    | Camada na qual serão exibidos as _flags_ do algoritmo e seu local.                                                                                                                                                   |