Os processos de validação do DSGTools são disponibilizados por meio da estrutra da ferramenta _`Processing`_, do próprio QGIS, por meio da criação de um provedor de algoritmos do DSGToools, tal qual o do GRASS, por exemplo.

A estrutura de provedor de algoritmos permite a criação de modelos pelo `Modelador em processamento` da `Caixa de Ferramentas de processamento` do QGIS, de modo a criar encadeamentos entre os próprios algoritmos do DSGTools, além de todos os outros disponibilizados pelo QGIS. Além disso, os algoritmos de validação podem ser aplicados em quaisquer formato de dados vetoriais lidos pelo QGIS, não mais sendo exclusivo para bancos PostgreSQL, como era na versão para o QGIS2.

Os algoritmos foram classificados em 7 (sete) categorias:

Classificação | Descrição
|----|------------------------|
| Geométricos   | Algoritmos que não compõem o grupo de **validação** do DSGTools que manipulam geometrias. |
| Correção      | Processos de validação que corrigem problemas apontados por outros de identificação do DSGTools. |
| Identificação | Apontam possíveis erros de validação. |
| Manipulação   | Alteram as geometrias de feição, sem a necessidade de identificação dos locais de atuação anteriormente. |
| De Rede       | Processos relacionados à validação de redes, utilizando-se de um conjunto de regras particular a cada rede (e.g. rede hidrográfica). |
| Topológicos   | Consideram o relacionamento topológico na checagem das regras de validação dos dados. |
| Outros        | Algoritmos complementares aos disponibilizados.​ |

## Processos geométricos

### Separar buraco do exterior de um polígono

Processo que separa o buraco da feição ("rosquinha"), apresentando duas feições como resultado: uma que representa o buraco que havia e outra que representa a feição original com o buraco preenchido.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de polígonos de entrada | Camada vetorial | Não | Camada a ser processada em busca de feições do tipo "rosquinha" de primitiva tipo polígono.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Camada externa | Camada vetorial | Não | Camada na qual serão exibidas as feições representativas da parte externa das feições com buraco.
Buraco | Camada vetorial | Não | Camada na qual serão exibidas as feições representativas da parte interna (buraco) das feições com buraco.

## Processos de correção

### Remover feições duplicadas

Processo que identifica e remove feições com um mesmo conjunto de atributos e geometrias iguais.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de feições duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições.

### Remover geometrias duplicadas

Processo que identifica e remove feições com geometrias iguais (não considera o conjunto de atributos das feições).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de geometrias duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Remover linhas pequenas

Processo que identifica e remove feições de primitiva do tipo linha com comprimentos menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de linhas pequenas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de comprimento de linha | Real | Não | Indica o comprimento mínimo que uma linha pode ter para que não seja considerada pequena.

### Remover polígonos pequenos

Processo que identifica e remove feições de primitiva do tipo polígono com áreas menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de polígonos pequenos.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de área | Real | Não | Indica a área mínima que um polígono pode ter para que não seja considerado pequeno.

## Processos de Identificação

### Identificar ângulos fora de limites

Identifica feições (polígonos ou linhas) que possuem vértices consecutivos que formam ângulos menores que um limite pré-estabelecido (tolerância).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de ângulos pequenos.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Ângulo mínimo | Real | Não | Indica o ângulo mínimo que pode ser formado por vértices consecutivos de uma feição para que não seja considerado inválido.

![_flags_ indicadas pelo processo `Identificar ângulos fora de limites`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao22.png)

### Identificar ângulos fora de limites na cobertura terrestre

Identifica feições (polígonos ou linhas) que possuem vértices consecutivos que formam ângulos menores que um limite pré-estabelecido (tolerância) na cobertura terrestre (CT). Neste processo, uma lista de camadas que compõem a CT é unificada, de modo a se comportarem como uma única camada (a camada de cobertura terrestre).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Lista de camadas vetoriais | Não | Camadas componentes da CT a serem processadas em busca de ângulos pequenos.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Ângulo mínimo | Real | Não | Indica o ângulo mínimo que pode ser formado por vértices consecutivos de uma feição para que não seja considerado inválido.

### Identificar buracos e sobreposições na camada de cobertura terrestre

Identifica feições (polígonos ou linhas) que possuem buracos ou sobreposições entre elas. Neste processo, uma lista de camadas que compõem a CT é unificada, de modo a se comportarem como uma única camada (a camada de cobertura terrestre).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas do tipo polígono da CT | Lista de camadas vetoriais | Não | Camadas componentes da CT de primitiva polígono a serem processadas em busca de buracos e sobreposições.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Camada de referência | Camada vetorial | Sim | Camada de limites da região a ser analisada.

![exemplo de _flag_ identificada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/gap_and_overlaps_earth_coverage_flag.png)

### Identificar buracos na camada

Identifica feições de camadas do tipo polígono que possuem buracos em sua composição.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de polígono de entrada | Camada vetorial | Não | Camada a ser processada em busca de buracos em suas feições.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

![exemplo de _flag_ identificada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/gap_on_layer_flag.png)

### Identificar e consertar geometrias inválidas

Identifica feições que possuem geometrias inválidas: auto-interseção, geometria vazia, nó sobreposto/duplicado, etc.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de geometrias inválidas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Consertar geometrias da camada de entrada | Booleano | Não | Indica se o algoritmo deve ser executado em modo de correção ou se deve apenas indicar as geometrias inválidas presentes.

### Identificar feições duplicadas

Processo que identifica feições com um mesmo conjunto de atributos e geometrias iguais.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de feições duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições.

### Identificar geometrias duplicadas

Processo que identifica feições com geometrias iguais (não considera o conjunto de atributos das feições).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de geometrias duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Identificar linhas duplicadas na cobertura terrestre

VAI SER RENOMEADO

### Identificar linhas pequenas

Processo que identifica feições de primitiva do tipo linha com comprimentos menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de linhas pequenas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de comprimento de linha | Real | Não | Indica o comprimento mínimo que uma linha pode ter para que não seja considerada pequena.

### Identificar polígonos duplicados intercamadas

Processo que busca por polígonos de mesma geometria. Não é considerado a tupla de atributos das feições, de modo a considerar todas as camadas selecionadas como uma única (e.g. **geometrias** iguais de camadas diferentes também são identificadas como _flag_).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas do tipo linha da cobertura terrestre | Lista de camadas vetoriais | Não | Camadas que serão processadas em busca de polígonos duplicados, considerando-se apenas a geometria das feições, como se fossem uma camada única.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas das camadas de entrada.

### Identificar polígonos pequenos

Processo que identifica feições de primitiva do tipo polígono com áreas menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de polígonos pequenos.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de área | Real | Não | Indica a área mínima que um polígono pode ter para que não seja considerado pequeno.

### Identificar pontas soltas

Processo que identifica feições de primitiva do tipo linha que estão a uma distância menor de outra feição à qual devesse ser atraída/estar conectada.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de linhas desconectadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Raio de busca | Real | Não | Distância mínima de uma feição a outra (de uma camada que devesse ser atraí-la) para que não seja considerada desconectada (ponta solta).
Camada de filtro do tipo linha | Lista de camadas vetoriais | Sim | Camadas do tipo linhas a serem adicionadas à regra de checagem de proximidade quando for buscar feições próximas à analisada.
Camada de filtro do tipo polígono | Lista de camadas vetoriais | Sim | Camadas do tipo polígono a serem adicionadas à regra de checagem de proximidade quando for buscar feições próximas à analisada.
Ignorar pontas soltas em linhas não segmentadas | Booleano | Não | .
Ignorar raio de busca na própria camada | Booleano | Não | Indica se o algoritmo deve considerar que as linhas de uma mesma camada SEMPRE se tocam.

![_zoom_ em uma das _flags_ levantadas.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao60.png)

### Identificar pontos duplicados intercamadas

Processo que busca por pontos de mesma geometria. Não é considerado a tupla de atributos das feições, de modo a considerar todas as camadas selecionadas como uma única (e.g. **geometrias** iguais de camadas diferentes também são identificadas como _flag_).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas do tipo linha da cobertura terrestre | Lista de camadas vetoriais | Não | Camadas que serão processadas em busca de pontos duplicados, considerando-se apenas a geometria das feições, como se fossem uma camada única.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas das camadas de entrada.

### Identificar sobreposições

Identifica feições de camadas do tipo polígono que se sobrepõem a outras.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de polígonos de entrada | Camada vetorial | Não | Camada a ser processada em busca de sobreposições entre suas feições.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

![exemplo de _flag_ identificada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/overlap_on_layer_flag.png)

## Processos de Manipulação

### Colar ao grid e atualizar camada

<DESCRICAO!>

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada .
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância | Real | Não | .

### Colar camadas em camadas

Atrai feições de uma camada a outra, de referência, quando a distância entre elas é menor ou igual ao raio de atração.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser colada à referência.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Camada de referência | Camada vetorial | Não | Camada a ser utilizada como referência para o deslocamento das feições da camada de entrada.
Raio de atração (_snap_) | Real | Não | Distância máxima para que uma feição da camada de entrada seja atraída à referência.
Comportamento | Lista de opções | Não | Modos sob os quais as operações de _snap_ serão executas.

<ADICIONAR UM QUADRO PARA EXPLICAR OS MODOS!>

### Cortar feições com áreas

Cortar feições de uma camada que possuem interseção (sobreposição) com outra, da camada de referência. Desta operação, surgem duas partes (interna e externa à feição de referência) e, assim, o usuário tem as opções de manter as partes internas, externas ou ambas (porém seccionadas) das feições que foram cortadas.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser cortada.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Camada de referência | Camada vetorial | Não | Camada a ser utilizada como referência para o corte das feições da camada de entrada.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de referência.
Comportamento | Lista de opções | Não | Opções de quais partes dos cortes devem ser mantidos.

### Desagregar geometrias

Separa as partes de feições com multi-partes em diversas partes simples.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ter a geometria de suas feições desagregada.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Dissolve polígono com mesmo conjunto de atributos

Une polígonos adjacentes que compartilham um mesmo conjunto de atributos.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser dissolvida.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Área max. a ser dissolvida | Real | Sim | Área máxima para que uma feição possa ser dissolvida a outra adjacente.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições.

![antes da execução do processo `Dissolver Polígonos com Atributos Comuns`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/diss_pol_atr_comum_antes.png)

![após a execução do processo `Dissolver Polígonos com Atributos Comuns`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/diss_pol_atr_comum_depois.png)

### Limpar geometrias

Algoritmo que utiliza o GRASS. Executa operações de _snap_, remoção de pontas soltas, quebra de linhas/limites em interseções de geometrias (remoção de _loop_ colapsado, por exemplo), remoção de ângulos pequenos (precisão do GRASS) e _snaps_.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser limpa.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Raio de atração (_snap_) | Real | Não | Distância entre as feições para que sejam coladas/atraídas.
Área mínima | Real | Não | Área mínima para que o polígono seja considerado pelo GRASS (áreas menores que este parâmetro serão eliminadas).

Problemas como os presentes na figura a seguir poderão ser resolvidos automaticamente gerando os resultados presentes na figura posterior.

![feições que apresentam inconsistências.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao23.png)

![feições da figura anterior após a aplicação do processo `Limpar geometrias`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao23_resultados.png)

### Remover geometrias vazias e atualizar camada

Remove feições registradas na camada associadas a uma geometria vazia.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ter a geometria de suas feições avaliadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Seccionar linhas com linhas

Quebra feições do tipo linha com outras da mesma camada que se tocam (forma um nó na interseção).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ter a geometria de suas feições avaliadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Raio de atração (_snap_) | Real | Não | Distância entre as feições para que sejam consideradas conectadas.

![antes do execução do processo `Seccionar Linhas com Linhas`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/line_on_line_overlay_before.png)

![resultados do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/line_on_line_overlay_after.png)

### _Snap_ hierárquico entre camadas

<DESCRICAO!>

<PARAMETROS!>

### Unir linhas com mesmo conjunto de atributos

Une linhas adjacentes que compartilham um mesmo conjunto de atributos. Por padrão somente linhas conectadas a 1 (uma) e somente 1 (uma) outra linha. Há a possibilidade do usuário definir se o algoritmo analisará casos em que mais de 2 (duas) linhas se encontram (ignorar a contrução de rede).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser dissolvida.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições.
Ignorar construção de rede | Booleano | Não | Indica se o algoritmo irá analisar casos em que mais de 2 (duas) linhas se encontram.

## Processos de Rede

### Ajustar conectividade de rede

Identifica pontas soltas e as une dentro de uma mesma camada (garante a conectividade da rede).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser dissolvida.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Raio de atração (_snap_) | Real | Não | Distância entre as feições para que sejam consideradas conectadas.

### Criar nós de rede de drenagem

Identifica e cria os nós de uma rede de drenagem.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de rede | Camada vetorial | Não | Camada do tipo linha que possui as feições da rede a ter os nós criados.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições sob o aspecto de continuidade da rede.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições sob o aspecto de continuidade da rede.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições sob o aspecto de continuidade da rede.
Camada de referência | Camada vetorial | Não | Camada de limites da região a ser analisada.
Camada de nascentes | Camada vetorial | Sim | Camada de pontos representativos de nascentes de água.
Camada de sumidouros | Camada vetorial | Sim | Camada de pontos representativos de sumidouros de água.
Camadas de corpos d'água | Lista de camadas vetoriais | Sim | Camadas do tipo polígono que possuem feições de corpos d'água.
Camada de vala | Camada vetorial | Sim | Camada do tipo linha de valas (verificar EDGV).
Raio de atração (_snap_) | Real | Não | Distância entre as feições para que sejam consideradas conectadas.
Camada de nós da rede | Camada vetorial | Não | Camada do tipo ponto que irá conter os nós da rede, classificados.

As classes dos nós da rede estão conforme <CITAÇÃO DO ARTIGO!>, sendo adicionada a classe ```Nó próximo a vala```, conforme a tabela abaixo:

<TABELA DE CLASSES DE NÓS!>

![classes de nós.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/node_classes.png)

### Verificar direcionamento de redes de drenagem

Identifica e cria os nós de uma rede de drenagem.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de rede | Camada vetorial | Não | Camada do tipo linha que possui as feições da rede a ter os nós criados.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições sob o aspecto de continuidade da rede.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições sob o aspecto de continuidade da rede.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições sob o aspecto de continuidade da rede.
Camada de nós da rede | Camada vetorial | Não | Camada do tipo ponto que contém os nós da rede, classificados.
Camada de referência | Camada vetorial | Não | Camada de limites da região a ser analisada.
Camada de sumidouros | Camada vetorial | Sim | Camada de pontos representativos de sumidouros de água.
Camada de nascentes | Camada vetorial | Sim | Camada de pontos representativos de nascentes de água.
Camadas de corpos d'água | Lista de camadas vetoriais | Sim | Camadas do tipo polígono que possuem feições de corpos d'água.
Camada de vala | Camada vetorial | Sim | Camada do tipo linha de valas (verificar EDGV).
Máximo de ciclos | Inteiro | Não | Número máximo de iterações de direcionamentos que o algoritmo irá executar.
Raio de atração (_snap_) | Real | Não | Distância entre as feições para que sejam consideradas conectadas.
Selecionar linhas válidas ao final do processo | Booleano | Não | Indica se as linhas verificadas e validadas pelo algoritmo devem ser selecionadas ao final da execução.

## Processos Topológicos

### Limpeza topológica de linhas

Semelhante ao processo `Limpar Geometrias`, funciona com a criação de uma camada de linhas unificada, para que faça uso da topologia do GRASS, que será usada para executar a limpeza conforme descrita no processo `Limpar Geometrias`.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas do tipo linha | Lista de camadas vetoriais | Não | Camadas do tipo linha a serem, conjuntamente, limpas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Raio de atração (_snap_) | Real | Não | Distância entre as feições para que sejam coladas/atraídas.
Área mínima | Real | Não | Área mínima para que o polígono seja considerado pelo GRASS (áreas menores que este parâmetro serão eliminadas).

A seguir, o estado inicial das camadas selecionadas:

![feições às quais serão aplicadas o processo `Limpeza Topológica`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao24.png)

Os efeitos do processo podem ser vistos abaixo:

![resultado do processo `Limpeza Topológica`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao24_resultados.png)

### Limpeza topológica de polígonos

Semelhante ao processo `Limpar Geometrias`, funciona com a criação de uma camada de polígonos unificada, para que faça uso da topologia do GRASS, que será usada para executar a limpeza conforme descrita no processo `Limpar Geometrias`.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas do tipo polígono | Lista de camadas vetoriais | Não | Camadas do tipo polígono a serem, conjuntamente, limpas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Raio de atração (_snap_) | Real | Não | Distância entre as feições para que sejam coladas/atraídas.
Área mínima | Real | Não | Área mínima para que o polígono seja considerado pelo GRASS (áreas menores que este parâmetro serão eliminadas).

A seguir, o estado inicial das camadas selecionadas:

![feições às quais serão aplicadas o processo `Limpeza Topológica`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao24.png)

Os efeitos do processo podem ser vistos abaixo:

![resultado do processo `Limpeza Topológica`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao24_resultados.png)

### Simplificação topológica de Douglas Peucker

Simplificação de geometrias por meio da redução de nós utilizando o algoritmo de Douglas Peucker. Pode tornar a geometria um pouco mais "pontuda".

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas do tipo polígono | Lista de camadas vetoriais | Não | Camadas do tipo polígono a serem simplificadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Limiar de Douglas Peucker | Real | Não | Distância usada como tolerância para o algoritmo de Douglas Peucker: distância entre um nó a corda que une os nós adjacentes.
Raio de atração (_snap_) | Real | Não | Raio de atração entre feições distintas.
Área mínima | Real | Não | Área mínima para que o polígono seja considerado como válido, de modo a não ser "colapsado".

## Outros Algoritmos

### Atualizar camada

Processo base para todos os processos de validação do DSGTools, é responsável pela atualização das feições de uma camada. Compara os dados da camada de entrada com outra que serve de controle/referência, de modo a atualizar tanto geometrias quanto atributos.

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas original | Camadas vetorial | Não | Camada a ter suas feições atualizadas.
ID de controle | Lista de atributos | Não | Atributo da camada original a ser utilizado como condição de comparação com a camada de controle.
Camada de controle | Camadas vetorial | Não | Camada a ser comparada com a original e ter as suas feições utilizadas como referência para a atualização das geometrias e valores de atributos em comum com feições da camada de entrada.
Manter feições da camada de entrada que não estão na saída | Booleano | Não | Indica se feições da camada original que não estão na camada de controle serão mantidas na camada original.

### Converter camada

Processo desenvolvido para realizar as operações da ferramenta de Conversão de Fontes de Dados do DSGTools, pode converter uma dada camada em outra, utilizando-se de filtros espaciais, por expressão além de um mapeamento por atributos de feições em outra camada vetorial do QGIS.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas de entrada | Camadas vetorial | Não | Camada a ser convertida.
Expressão da camada de entrada | Texto | Sim | Expressão a ser aplicada na camada de entrada de modo a filtrar suas feições.
Camadas filtrante | Camadas vetorial | Sim | Camada a ser utilizada como referência de filtro espacial.
Expressão da camada filtrante | Texto | Sim | Expressão a ser aplicada na camada filtrante de modo a filtrar suas feições.
Comportamento | Lista de opções | Sim | Opções de filtro espaciais suportados pelo processo que serão aplicada à camada de entrada com a camada filtrante como referência.
Mapa JSON | Arquivo | Sim | Mapa de feições a ser aplicado às feições da camada de entrada de modo a torná-las compatível com o modelo de dados de saída desejado.
Camadas de saída | Camadas vetorial | Não | Camada na qual as feições da camada de entrada que, após aplicados os filtros e mapa de feição, serão armazenadas.

### Executar FME _Workspace_ remotamente

Processo desenvolvido para conectar rotinas do `FME Workspace Runner` com o QGIS, de modo a integrar tabelas do FME com o processo produtivo no QGIS, como por exemplo, permite a inclusão de tabelas feitas no `FME` em um modelo (_workflow_) a ser executado no QGIS.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Endereço do servidor | Texto | Não | Endereço (usualmente o IP, no formato padrão) do `FME Server` do qual deseja-se executar uma tabela.
_Workspace_ | Lista de opções | Sim | Lista de tabelas disponíveis no servidor inserido, de onde será escolhida a tabela do FME a ser executada pelo processo.
Parâmetros | Parâmetros do processo | Não | Parte da interface que será automaticamente populada de acordo com os parâmetros da tabela do `FME` escolhida.

### Executar inventário de arquivos

Processo que procura por arquivos em um determinado diretório, que pode ser utilizado para identificar todos os arquivos georreferenciados deste diretório. Ao final do processo, é criado uma camada que expõe a visualização de todos os arquivos encontrados, identificados com o arquivo de leitura, além de dar a possibilidade de copiar os todos os arquivos encontrados para uma pasta.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Diretório de entrada | Diretório | Não | Diretório em que os arquivos serão procurados.
Tipo de busca | Lista de opções | Não | Indicam as duas opções de procura: procurar somente pelos arquivos com as extensões indicadas ou todos os arquivos **exceto** pelos que possuem as extensões indicadas.
Extensões | Lista de opções múltiplas | Não | Lista de extensões a serem consideradas pelo algoritmo.
Copiar arquivos para saída | Booleano | Não | Indica se os arquivos encontrados serão copiados para a pasta de saída.
Copiar arquivos para pasta | Diretório | Sim | Diretório em que os arquivos serão salvos. Caso não seja preenchido, os arquivos serão para um diretório temporário e posteriormente removidos.
Camada de inventário | Camada vetorial | Sim | Camada de saída em que serão exibidos todos os arquivos georreferenciados encontrados no diretório de entrada. Suas feições são atributadas com o diretório do arquivo de origem. Caso não seja preenchido, os dados serão salvos em uma camada temporária.

### Gerar _flags_

Processo base para todos os processos de validação do DSGTools, é responsável por gerar as camadas representativas de _flags_ identificadas pelos processos.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas de entrada | Camadas vetorial | Não | Camada a ter as _flags_ exibidas.
Campo do texto da _flag_ | Lista de atributos | Não | Definição de atributo a se.
Camadas filtrante | Camadas vetorial | Não | Atributo a ser utilizado como representativo da _flag_ de modo a identificar qual feição está com o aviso indicado na mensagem de erro.
Esquema da tabela | Texto | Sim | Esquema no banco de dados em que a tabela de _flags_ estará inserida.
Nome da tabela | Texto | Não | Nome da tabela que irá ser utilizada para salvar as _flags_.
Coluna geométrica | Texto | Não | Coluna que irá armazenar a informação espacial das _flags_.
Campo do texto da _flag_ | Texto | Não | Nome do atributo que irá conter a mensagem de erro das _flags_.
SRC | Lista de opções | Não | Sistema de referência de coordenadas da camada de _flags_.

### Gerar _grid_ sistematicamente

Processo base para todos os processos de validação do DSGTools, é responsável por gerar as camadas representativas de _flags_ identificadas pelos processos.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Escala base | Lista de opções | Não | .
Escala desejada | Lista de opções | Não | .
Tipo de índice | Lista de opções | Não | .
Índice | Texto | Não | .
SRC | Lista de opções | Não | Sistema de referência de coordenadas da camada de _grid_ gerada.
