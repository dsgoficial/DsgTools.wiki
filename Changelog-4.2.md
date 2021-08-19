## Alterações da versão 4.2  

Entre uma série de mudanças de versões do QGIS, o DSGTools se modernizou e acompanhou as atualizações do _software_ por meio de correções de _bugs_, melhorias de desempenho e experiência de usuário além de algumas novas ferramentas.

O DSGTools 4.2 é desenvolvido para a versão LTR atual do QGIS, a QGIS 3.16.9 - Hannover, embora funcione com outras versões do QGIS.


## Lançamentos 

### Provedor de Algoritmos do DSGTools no QGIS

Além da manutenção de algoritmos já existentes, foram adicionados alguns outros, conforme apresentados a seguir.


#### Algoritmos de validação

**1. Aplicar regras de atributos**

Este algoritmo provê uma interface de modo que o usuário consiga verificar se uma camada respeita um conjunto de regras para o preenchimento correto de atributos ou conjunto de atributos.

Criando as regras

![gif de exemplo de funcionamento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_wrong_set_of_attributes.gif)

Importando as regras

![gif de exemplo de funcionamento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_wrong_set_of_attributes_2.gif)

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

| Parâmetro                      |              Tipo               | Opcional | Descrição                                                                                                    |
| ------------------------------ | :-----------------------------: | :------: | ------------------------------------------------------------------------------------------------------------ |
| Descrição                    |              Texto               |   Não    | Descrição da regra a ser aplicada ao atributo.                                                               |
| Camada e atributo                |         Camada vetorial/atributo         |   Não    | Camada referência sob a qual será aplicada a regra de atributo.                                              |
| Expressão                     |              Texto               |   Não    | Expressão no formato QgsExpression que será aplicada ao atributo em questão.                                 |
| Tipo de erro                     |         Lista de opções         |   Não    | Tipo do erro a ser atribuído à feição no arquivo de flags.                                                   |
| Cor                          | Nome de cor/Notação HTML |   Não    | Cor que será aplicada ao atributo na tabela de atributos da camada em questão.                               |
| Camada de flag tipo ponto                    |         Camada Vetorial         |   Sim    | Camada que receberá as _flags_ de primitiva do tipo ponto observada por quaisquer das regras preenchidas.    |
| Camada de flag tipo linha               |         Camada Vetorial         |   Sim    | Camada que receberá as _flags_ de primitiva do tipo linha observada por quaisquer das regras preenchidas.    |
| Camada de flag tipo polígono                  |         Camada Vetorial         |   Sim    | Camada que receberá as _flags_ de primitiva do tipo polígono observada por quaisquer das regras preenchidas. |


**1. Identificar polígonos alongados**

Processo que busca por polígonos cuja proporção entre área e perímetro sejam menores que uma determinada proporção, de modo a identificar polígonos cuja feição é muito alongada.

Importante considerar o fato de que áreas crescem em razão quadrática, ao passo que o perímetro é uma medida linear, de modo que este efeito é melhor percebido em polígonos maiores.

![gif de exemplo de funcionamento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_polygon_slivers.gif)

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

| Parâmetro                              |            Tipo            | Opcional | Descrição                                                                                                                                                                                                            |
| -------------------------------------- | :------------------------: | :------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Polígonos a serem verificados          | Lista de camadas vetoriais |   Não    | Camadas que serão processadas em busca de polígonos considerados alongados.                                                                                                                                          |
| Processar apenas feições selecionadas  |          Booleano          |   Não    | Indica se o algoritmo deve ser executado apenas para as feições selecionadas das camadas de entrada.                                                                                                                 |
| Ignorar geometrias vazias e inválidas  |          Booleano          |   Não    | Indica se o algoritmo deve desconsiderar feições cuja geometria seja inválida ou vazia. Caso não se ignore e exista uma feição deste tipo, o algoritmo encerrará com erro.                                           |
| Tolerância para a razão área-perímetro |            Real            |   Não    | Valor mínimo (inclusive) tolerável para a razão entre área e perímetro de uma feição de modo que esta feição seja considerada OK. Caso a razão seja inferior a este valor, o polígono será apontado como uma _flag_. |
| Identificar polígonos alongados flags  |      Camada vetorial       |   Sim    | Camada na qual serão exibidos as _flags_ do algoritmo e seu local.                                                                                                                                                   |