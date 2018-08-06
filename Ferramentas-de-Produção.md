Um conjunto de ferramentas de produção está sendo adicionado ao DsgTools, de forma que possam auxiliar os usuários em suas atividades de produção de geoinformação.

![ferramentas de produção.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao1.png)

## Realizar Validação de Banco de Dados

As ferramentas de validação atualmente disponíveis são capazes de identificar e resolver diversos problemas geométricos que ocorrem no processo de produção de geoinformação vetorial. Essas ferramentas são um primeiro passo na garantia da qualidade geométrica. Elas podem ser acessadas pelo menu principal ou pelo botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao.png). Nos itens seguintes será mostrado o objetivo de cada ferramenta e como usá-las.

### Visão Geral

O primeiro passo para usar as ferramentas de validação é selecionar o banco de dados EDGV que se deseja validar geometricamente. Isso se faz clicando no botão "Abrir" como se pode ver na figura seguinte.

![escolhendo um banco.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao2.png)

Com a seleção do banco de dados desejado é possível ver a lista de processos disponíveis. Atualmente existem 33 (trinta e três) processos disponíveis. Na próxima seção serão analisados, em detalhes, cada um desses processos.

### Processos Disponíveis

Todos os processos funcionam em todas as camadas existente no banco de dados selecionado. Existem processos de identificação de erros e processos de correção de erros.

Os processos de identificação apenas levantam _flags_ (erros marcados para posterior análise do operador) enquanto que os processos de correção executam modificações nas camadas, deixando-as em modo edição para posterior ratificação (ou não) de correção pelo operador. Todas as unidades de medida utilizadas como parâmetros nos processos de validação possuem a mesma unidade da camada original.

A figura seguinte mostra os processos disponíveis e o botão para rodar os processos em destaque.

![processos disponíveis.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao3.png)

Todos os processos necessitam de parâmetros para serem executados, eles são diferentes de acordo com cada processo, com exceção da seleção de classes. Os processos podem ser rodados em um conjunto de classes, permitindo ao usuário do DsgTools mais rapidez na correção de problemas específicos de uma dada classe.

#### __Colar Camada em Camada__

Este processo atrai uma camada para outra camada, ou seja, funciona entre camadas. Este processo é util para garantir a resolução de problemas de sobreposição e vazios (_gaps_) entre as camadas selecionadas. O processo necessita que uma classe seja determinada como referência, desta forma todas as feições da outra classe serão atraídas para a referência. A figura abaixo mostra problemas de vazio entre camadas.

![problemas de gap e sobreposição.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao4.png)

Para resolver este problema o processo será rodado com os parâmetros presentes na figura abaixo.

![parâmetros do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao5.png)

O resultado pode ser visto na próxima figura.

![problema resolvido.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao6.png)

#### __Colar Geometrias__

Processo que usa o GRASS de forma semelhante ao "Limpar geometrias", porém ele apenas executa o _snap_. Este processo funciona dentro de uma camada, não entre camadas. Na figura abaixo podemos ver uma geometria com erro de aquisição.

![geometria com erro.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao7.png)

Após rodar o processo o resultado é o seguinte com os parâmetros da figura seguinte temos o resultado apresentado na figura abaixo desta.

![parâmetros do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao8.png)

![geometria após o Colar (_Snap_).](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao9.png)

#### __Colar Linhas na Moldura__

O processo de colar linhas na moldura prolonga linhas e faz o snap das mesmas para a moldura do produto. O processo densifica a moldura criando novos vértices nela que são usados no processo de fechamento de áreas usado no processo "Fechar polígonos de Cobertura Terrestre". Da mesma forma como o processo de identificação de linhas pequenas é necessário que o operador informe a tolerância para o processo e as classes que serão processadas no diálogo mostrado abaixo.

![parâmetros do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao10.png)

O funcionamento do processo trabalha em situações como a presente na imagem seguinte.

![funcionamento do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao11_.png)

Gerando o resultado a seguir.

![resultado do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao12_.png)

#### __Colar na Grade__

Este processo funciona com o uso da função ST_SnapToGrid do PostGIS, que cola todos os pontos da geometria num grid regular. O objetivo desta ferramenta é ajustar a precisão das coordenadas. Ele é essencial para que os processamentos topológicos corretamente, para garantir que, por exemplo, duas geometrias se toquem de fato.

Sem o uso desse processo, mesmo que duas geometrias teoricamente se toquem (por terem sido adquiridas com o snap do QGIS ligado), não é possível obter o resultado esperado de uma relação de "toca" por exemplo.

Resumindo, esse processo deve ser rodado para, por exemplo, truncar uma coordenada com 17 casas decimais para uma coordenada com apenas 3 casa decimais.

Os parâmetros desse processo são os presentes na figura abaixo.

![parâmetros do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao13.png)

#### __Cortar Elementos Utilizando Áreas como Referência__

Este processo permite que o usuário seccione feições a partir das de uma camada do tipo polígono selecionada, escolhendo manter a parte que coincide com o interior do polígono, ou com o exterior.

< TEXTO AUSENTE >

#### __Criar Nós da Rede__

Este processo identifica e cria todos os nós da rede, classificando-os dentre 12 classes, conforme a imagem a seguir.

![classes de nós.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/node_classes.png)

Para a execução do processo, é necessário o fornecimento dos seguintes parâmetros:

+ ```Only Selected```: criar nós somente as feições da rede selecionadas;
+ ```Network Layer```: camada da rede [de hidrografia] a ser direcionada;
+ ```Search Radius```: distância considerada para a classificação dos nós quanto ao posicionamento espacial relativo às camadas de + comparação (moldura e camadas de corpo d'água);
+ ```Sink Layer```: camada que contém os sumidouros da rede; e
+ ```Reference and Water Body Layers```: camada de referência dos limites representados no conjunto de dados a serem validados (normalmente é a moldura) e todas as camadas que possuem feições representativas de corpos d'água que se relacionam com a rede.

Caso a opção ```Only Selected```, as linhas da rede selecionadas serão interpretadas como se fossem a rede em sua completude e, assim, pontas soltas serão entendidas como início ou fim de trecho (próprios ou impróprios) a fim de classificar os nós, desconsiderando-se todas as demais da camada de rede que não estiverem selecionadas.

#### __Desagregar Geometrias__

Esse processo separa multigeometrias facilitando o processamento das mesmas pelo banco de dados. Ou seja, caso se tenha um arquipélago com um único ID no banco de dados, eles serão separados criando um ID para cada ilha componente do arquipélago.

#### __Dissolver Polígonos com Atributos Comuns__

Processo desenvolvido a fim de juntar polígonos adjacentes da mesma camada que compartilhem um mesmo subconjunto de atributos.

Caso o usuário não forneça uma lista de atributos a serem ignorados, por padrão serão considerados todos os atributos da camada, desconsiderando-se apenas atributos calculados OTF pelo DSGTools (comprimento, área, etc) e ID de feição.

Parâmetros do processo:

- ```Only Selected```: caso marcado, o processo irá ser executado apenas nas feições selecionadas da camada escolhida;
- ```Attribute Black List (comma separated)```: campo em que o usuário deverá preencher todos os atributos que não devem ser considerados quando for compará-los para a decisão de se agregar ou não as feições da camada escolhida. Os atributos devem ser listados separados por (somente) vírgulas;
- ```Classes```: camadas que terão feições adjacentes que compartilhem o mesmo subconjunto de atributos agregados; e
- ```Max Dissolve Area```: área máxima que um polígono deve ter a fim de ser dissolvido. Caso o valor dado seja 0, todo e qualquer caso de adjacência com compartilhamento de definido subconjunto de atributos será dissolvido.

Note que este comportamento é somente intra-camada, isto é, feições da mesma camada são agregadas, mesmo que mais de uma camada seja selecionada e estas possuam o mesmo subconjunto escolhido de atributos.

Abaixo, um comparativo de duas feições antes e depois da execução:

![antes da execução do processo `Dissolver Polígonos com Atributos Comuns`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/diss_pol_atr_comum_antes.png)

![após a execução do processo `Dissolver Polígonos com Atributos Comuns`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/diss_pol_atr_comum_depois.png)

#### __Fechar Polígonos de Cobertura Terrestre__

Para este processo funcionar é necessário que exista uma configuração de cobertura terrestra para o banco de dados selecionado. O processo de configuração de cobertura terrestre pode ser visto em no tópico `Cobertura Terrestre`.

O processo funciona realizando a criação de polígonos delimitados por feições do tipo "linha", conforme estipulado na configuração de cobertura terrestre. Para cada área criada é feita a verificação da existência ou não de centróides (feições pontuais que contém os atributos da área delimitada). Caso haja apenas um centróide todos os atributos são copiados para a classe correspondente, finalizando a criação do polígono componente da cobertura terrestre. Caso não haja centróide, ou haja centróides conflitantes em uma mesma área, há a criação de _flags_ para posterior intervenção do operador.

A figura a seguir mostra um exemplo de uso da ferramenta.

![comparativo antes e depois do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao14.png)

#### __Forçar Validade de Geometrias__

Esse processo funciona com o uso da função `ST_MakeValid` do PostGIS. Ele roda em todas as feições levantadas pelo processo "Identificar geometrias inválidas". A seguir, mostram-se o antes e depois do processo para dois casos de autointerseção.

![exemplo 1 de erro de autoinserção e resultado do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao15.png)

![exemplo 2 de erro de autoinserção e resultado do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao16.png)

#### __Identificar Buracos e Sobreposições em Camadas de Cobertura Terrestre__

Desenvolvido para realizar a validação da cobertura terrestre de uma carta, este processo identifica os buracos e as sobreposições entre as feições componentes de todas as camadas apontadas como componentes da cobertura terrestre.

Para a EDGV 2.1.3, define-se a cobertura terrestre pelas seguintes classes:

Categoria   | Classe
------------|--------------
Hidrografia | Massa_Dagua
Hidrografia | Trecho_Massa_Dagua
Relevo      | Terreno_Exposto
Localidades | Area_Edificada
Vegetacao   | Floresta
Vegetacao   | Campinarana
Vegetacao   | Caatinga
Vegetacao   | Mangue
Vegetacao   | Campo
Vegetacao   | Cerrado_Cerradao
Vegetacao   | Veg_Cultivada
Vegetacao   | Macega_Chavascal
Vegetacao   | Estepe
Vegetacao   | Brejo_Pantano
Vegetacao   | Restinga

O objetivo do processo `Identificar Buracos e Sobreposições em Camadas de Cobertura Terrestre` é garantir o pré-requisito de que as camadas da cobertura terrestre se estendem, de maneira complementar entre si, toda a superfície representada. 

Por ser um processo de identificação, os problemas encontrados não são corrigidos de maneira automática e são apontados ao usuário por meio de _flags_.

Desta forma, para a execução é necessário os seguintes parâmetros:

- ```Reference and Layers```: a camada de referência é a que contém os limites da área representada enquanto as camadas a serem adicionadas são todas as componentes da cobertura terrestre presentes.

![exemplo de _flag_ identificada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/gap_and_overlaps_earth_coverage_flag.png)

#### __Identificar Buracos na Camada__

Tal qual o processo `Identificar Buracos e Sobreposições em Camadas de Cobertura Terrestre`, o `Identificar Buracos na Camada` identifica buracos em camadas. Neste caso, porém, o comportamento é apenas de identificação de **buracos** e funciona de maneira intra-camada, isto é, cada camada terá cheque de buracos dentro de suas feições, como pode ser visto no exemplo de _flag_ identificada abaixo.

![exemplo de _flag_ identificada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/gap_on_layer_flag.png)

O único parâmetro do processo é a lista de camadas a terem suas feições inspecionadas.

#### __Identificar Pontas Soltas__

Processo de validação que serve para indicar problemas de conectividade. Recebe como parâmetros a camada a serem validada, o raio de busca, um parâmetro de escolha de somente os selecionados, a lista de filtros e o tipo de identificação, a saber: 

+ `Considerar pontas soltas em linhas não segmentadas`: essa opção serve para identificar problemas de construção de rede; e 
+ `Ignorar pontas soltas em linhas não segmentadas`: esta opção serve para validar linhas que serão utilizadas para fechar áreas.

O processo de identificação de pontas soltas inventaria todos os pontos de início e fim de trechos e contabiliza a conectividade entre eles. Pontos que se relacionam com apenas uma linha são candidados a pontas soltas. 

Após a definição dos candidatos, é criado um _buffer_ em torno de cada candidato e por meio desse _buffer_ é feita uma consulta espacial nos filtros para determinar feições candidatas a filtro. Em seguida, em cada candidato é comparado com o buffer e o ponto candidato: se há intersecção de pelo menos um elemento filtro com o _buffer_ e o ponto candidato não toca (caso que considera as linhas não segmentadas)/intersecta (caso que ignora as linhas não segmentadas) o filtro, o ponto candidato continua na lista de possíveis erros.

Por fim, é feita uma filtragem final com a própria camada para eliminar os pontos de início e fim de trecho.

Abaixo, temos um exemplo de aplicação do processo.

![parâmetros utilizado na execução.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao61.png)

![resultado da execução.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao62.png)

![_zoom_ em uma das _flags_ levantadas.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao60.png)


#### __Identificar Sobreposições na Camada__

Tal qual o processo `Identificar Buracos e Sobreposições em Camadas de Cobertura Terrestre`, o `Identificar Sobreposições na Camada` identifica sobreposições em camadas. Neste caso, porém, o comportamento é apenas de identificação de **sobreposições** e funciona de maneira intra-camada, isto é, cada camada terá cheque de buracos dentro de suas feições, como pode ser visto no exemplo de _flag_ identificada abaixo.

![exemplo de _flag_ identificada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/overlap_on_layer_flag.png)

O único parâmetro do processo é a lista de camadas a terem suas feições inspecionadas.

#### __Identificar Geometrias Duplicadas__

Processo que identifica geometrias repetidas no banco de dados. Para cada geometria duplicada é levantada uma _flag_.

#### __Identificar Geometrias Inválidas__

Este processo funciona com o uso da função `ST\_IsValid` do PostGIS. Sendo assim, polígonos com autointerseção ou conforme as figuras do método `Forçar validade de geometrias` são inválidos e, portanto, identificados por meio de _flags_.

#### __Identificar Geometrias não Simples__

O processo funciona gerando _flags_ para geometrias não simples. O conceito pode ser visto na próxima imagem, onde as feições (b) e (d) são não simples e as (a) e (c), são simples.

![exemplos de geometrias simples e não simples.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao17.png)

#### __Identificar Linhas Pequenas__

Este processo funciona de maneira simples: identifica, de acordo com um comprimento limite, linhas pequenas e levanta _flags_ para cada uma delas.

#### __Identificar Vértices Próximos a Arestas__

Este processo necessita da entrada de uma tolerância indicada pelo operador para identificar os vértices que são considerados muito próximo a arestas. A entrada da tolerância é feita por meio da janela da próxima figura que é mostrada ao operador no momento da execução do processo.

![parâmetros do processo `Identificar vértices próximos a arestas`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao18.png)

O funcionamento pode ser exemplificado com o uso da feição mostrada na figura seguinte. O vértice em destaque com o quadrado amarelo será identificado e levantado como _flag_ por estar a uma distância menor que a tolerância da aresta presente logo abaixo dele.

![funcionamento do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao19.png)

#### __Identificar Áreas Pequenas__

Processo que funciona exatamente como o `Identificar linhas pequenas`, porém a tolerância usada é a área mínima a ser comparada.

#### __Identificar Ângulos Fora de Limites__

Este processo funciona identificando vértices de feições do tipo linha e área que formam ângulos fora de um limite pré-estabelecido. Este limite deve ser fornecido pelo operador no momento de execução do processo. Abaixo, pode-se ver a entrada do valor de 10° como limite.

![parâmetros do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao20.png)

Considere que a feição analisada será a da próxima figura.

![feição a ser analisada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao21.png)

Quando finalizado, o processo levantará _flags_ para posterior intervenção do operador, marcando os vértices mostrados na figura abaixo.

![_flags_ indicadas pelo processo `Identificar ângulos fora de limites`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao22.png)

#### __Limpar Geometrias__

Este processo funciona com o uso do GRASS, executando os seguintes passos:

- carregamento na estrutura do GRASS com o uso do _snap_ conforme os parêmetros informados pelo operador;
- quebra de linhas/limites em interseções e também quebra de linhas/limites que formam um _loop_ colapsado;
- remoção de pequenos ângulos (tão pequenos que são medidos como 0°); e
- remoção de pontas soltas.

Resumindo, problemas como os presentes na figura a seguir são resolvidos automaticamente gerando os resultados presentes na figura posterior.

![feições que apresentam inconsistências.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao23.png)

![feições da figura anterior após a aplicação do processo `Limpar geometrias`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao23_resultados.png)

#### __Limpeza Topológica__

Este processo é muito semelhante ao processo `Limpar Geometrias`, funciona, porém, com a criação de uma camada unificada, para que faça uso da topologia do GRASS, que será usada para executar a limpeza conforme descrita no processo `Limpar Geometrias`.

A seguir, o estado inicial das camadas selecionadas:

![feições às quais serão aplicadas o processo `Limpeza Topológica`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao24.png)

Os efeitos do processo podem ser vistos abaixo:

![resultado do processo `Limpeza Topológica`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao24_resultados.png)

Abaixo pode-se ver os parâmetros usados neste exemplo.

![parâmetros do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao25.png)

Uma aplicação recomendada para este método é a análise da cobertura terrestre.

#### __Remover Feições Duplicadas__

Processo de remoção que funciona usando as _flags_ levantadas pelo processo `Identificar geometrias duplicadas`.

#### __Remover Geometrias Vazias__

Este funciona removendo feições cujas geometrias são nulas. Ao término do processo é possível ver em detalhes quantas feições foram removidas abrindo-se o log de mensagens do QGIS.

#### __Remover Linhas Pequenas__

Este processo funciona removendo feições a partir das _flags_ levantadas tal qual no processo `Identificar linhas pequenas`.

#### __Remover Áreas Pequenas__

Este processo funciona removendo feições a partir das _flags_ levantadas tal qual no processo `Identificar áreas pequenas`.

#### __Seccionar Linhas com Linhas__

Processo intra-camada que garante que as interseções de linhas sejam nós, isto é, que as linhas que se cruzem iniciem/terminem nesses encontros. Nos casos em que uma linha está dentro do raio de atração de uma ponta, há o snap e a quebra das linhas.

Para a execução, é importante o entendimento do conceito de ponta libre de primeira ordem: uma extremidade de linha que não possui outras linhas dentro de uma área (normalmente é dado um raio máximo de distância).

`Seccionar Linhas com Linhas` que alguns outros processos sejam executados após a sua execução propriamente dita, sendo eles: `Limpeza Topológica`, `Identificar Feições Duplicadas` e `Remover Linhas Pequenas`.

Assim, para o processo, são necessários os seguintes parâmetros:

- ```Comprimento```: máximo comprimento para que uma linha seja considerada "pequena";
- ```Min Area```: parâmetro obrigatório para a montagem do processo, mas que não possui efeitos práticos para o `Seccionar Linhas com Linhas`;
- ```Snap```: raio de atração para a interpretação de pontas livres de primeira ordem;
- ```Classes```: lista de camadas a serem verificadas;
- ```Coordinate Precision```: precisão a ser utilizada para a realização do _snap_ entre as feições;
- ```Only Selected```: executar o processo somente para as feições selecionadas de cada camada da lista de camadas; e
- ```Only First Order Lines```: opção que indica se somente linhas com pontas soltas de primeira ordem poderão ser eliminadas, caso sejam consideradas pequenas (e.g. linhas internas à rede formada pelas linhas não serão eliminadas, mesmo que sejam pequenas).

A seguir, tem-se o antes e depois da execução deste processo em um conjunto de linhas.

![antes do execução do processo `Seccionar Linhas com Linhas`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/line_on_line_overlay_before.png)

Abaixo pode-se ver os resultados obtidos (note que a quantidade de trechos mudou).

![resultados do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/line_on_line_overlay_after.png)

#### __Simplificação Topológica de Douglas Peucker__

Este processo permite que o algoritmo de simplificação Douglas Peucker seja executado de maneira topólogica em múltiplas camadas. Todas as camadas selecionadas são unificadas para formarem uma única estrutura topológica antes da execução do algoritmo. Esta unificação permite que a simplificação não gere problemas de sobreposição ou vazios entre as camadas selecionadas. Na figura abaixo é possível ver um exemplo de camadas antes da execução do algoritmo.

![feições antes da execução do processo `Simplificação Topológica de Douglas Peucker`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao26.png)

Os parâmetros para a execução desse processo são os presentes mostrados na figura abaixo.

![parâmetros do processo.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao27.png)

No caso da figura mostrada anteriormente, o resultado é o visto a seguir.

![resultado do processo `Simplificação Topológica de Douglas Peucker`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao28.png)

#### __Unir Linhas com Atributos Comuns__

Com esta ferramenta, é possível unir linhas que possuam um atributo em comum e que se toquem. Abaixo, um exemplo de parâmetros e resultados obtidos.

![seleção das feições.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao64.png)

Neste exemplo, duas das três partes selecionadas, conforme imagem anterior, possuem um atributo em comum, enquanto e terceira parte, não.

![tabelas de atributos das feições selecionadas.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao63.png) 

Assim, quando rodado, o processo une apenas as que possuíam atributos em comum.

![parâmetro utilizados nesta execução.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao63.png)

#### __Verificador de Regras Espaciais__

Este processo necessita de uma configuração de regras topológicas para funcionar. Essa definição de regras é feita por meio da aba ```Regras``` na ```Caixa de ferramentas de validação```. O acesso ao editor de regras é feito por meio do botão `Mostrar editor de regras espaciais`. Ao se clicar nesse botão, a caixa de diálogo presente na figura abaixo será mostrado.

![criação de regras de validação.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao28.png)

A edição de regras é feita conforme a figura seguinte.

![edição de regras de validação já criadas.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao29.png)

Ao fim da seleção dos valores de `Camada #1`, `Necessidade`, `Predicado espacial`, `Camada #2` e `Cardinalidade` deve-se clicar em `Inserir Regra` para adicioná-la a lista de regras já existentes. Da mesma forma, é possível remover regras clicando-se em uma já existente e posteriormente clicando em `Remover Regra`. Ao término do processo deve-se clicar em `Ok` para salvar a configuração de regras.

Resta ao operador executar o processo para que sejam levantadas _flags_ para cada erro apontado pela verificação das regras estabelecidas.

#### __Verificar Direcionamento de Rede__

Processo projetado para a validação topológica da rede, baseada no relacionamento entre os componentes da rede hidrológica. Para a sua execução, os nós da rede devem ter sido anteriormente gerados, mesmo que não tenha sido gerado pelo processo `Criar Nós da Rede` (embora seja fortemente recomendado a criação e gestão de nós de forma automática por este processo).

Durante sua execução, o processo verifica a conformidade e correção, executando, sempre que possível, correções nas linhas componentes da rede hidrológica sendo validada. Considerando-se estas alterações, a rede pode assumir um comportamento bastante maleável e, assim, o processo foi concebido de maneira recursiva, de modo a tentar incorporar as alterações na rede proporcionadas por estas correções à medida que ocorrem e, por fim, mantendo o estado da rede o mais atualizado possível.

Paramâmetros do processo:

- `Select All Valid Lines`: indica se ao final do processo as linhas que foram consideradas válidas serão selecionadas;
- `Node Layer`: camada que contém os nós da rede a ser validada;
- `Search Radius`: distância considerada para a classificação dos nós quanto ao posicionamento espacial relativo às camadas de comparação (moldura e camadas de corpo d'água);
- `Network Layer`: camada da rede [de hidrografia] a ser direcionada;
- `Max. Directioning Cycles`: o número máximo de ciclos de direcionamento a serem executados;
- `Reference and Water Body Layers`: camada de referência dos limites representados no conjunto de dados a serem validados (normalmente é a moldura) e todas as camadas que possuem feições representativas de corpos d'água que se relacionam com a rede; e
- `Sink Layer`: camada que contém os sumidouros da rede.

O processo utiliza a sequência de nós componentes das linhas como forma de definir o sentido de fluxo da rede hidrológica.

![exemplo de rede sendo direcionada](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/direcionamento_rios.png)

### Verificando as flags levantadas pelos processos

A aba `Flags` possui a tabela de _flags_ levantadas por cada processo de validação para o banco de dados selecionado. A seguir, há um exemplo de _flags_ para o processo `Identificar geometrias duplicadas`

![exemplo de visualização _flags_ geradas](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao31.png)

Na tabela de _flags_ é possível ver a classe onde foi levantada a _flag_, o id da feição que deu origem a _flag_, a motivo da _flag_ ter sido levantada, uma coluna que futuramente será usada para marcar se a _flag_ já foi corrigida pelo operador e a dimensão da _flag_ (ponto – 0, linha – 1, área – 2).

Para visitar a _flag_ para inspeção do operador basta que seja clicado o botão direito do mouse em uma das _flags_ para ver um menu com a opção `Zoom para a flag` como se pode ver na figura a seguir. 

![opção `Zoom para a flag`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao32.png)

Isso irá carregar a camada de _flags_ e centralizará a visualização do QGIS na _flag_ selecionada.

### Histórico de Validação

O histórico permite ao operador verificar todas as execuções de processos de validação informando nome do processo, o log do processo, o estado do processo ao término da execução e a data/hora do processo. O histórico é acessado pelo botão `Abrir Histórico` presenta na aba `Processos` .

![histórico de processos.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao33.png)

## Ferramenta de (Re)Classificação de Feições

### Criando uma configuração de reclassificação

Conforme a [criação de ajustes de reclassificação](https://github.com/dsgoficial/DsgTools/wiki/Cat%C3%A1logo-de-Servidores#ajustes-de-reclassifica%C3%A7%C3%A3o) no capítulo de `Catálogo de Servidores`.

### Utilizando um ajuste de reclassificação

Ao se iniciar a ferramenta se tem acesso ao seguinte diálogo.

![janela inicial do reclassificador.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao34.png)

O primeiro passo é selecionar o banco de dados para se usar o reclassificador. Com isso feito é possível ter acesso à caixa de diálogo abaixo. Clicando-se na área em destaque é possível minimizar o seletor de bancos de dados.

![banco selecionado.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao35.png)

O pŕoximo passo é selecionar ou criar um ajuste de reclassificação. O botão `Ajustar` permite que se crie um ajuste conforme já abordado neste manual. Sendo assim, partiremos para a seleção de um ajuste. Para tanto, basta clicar em `Selecionar configuração gravada (opcional)`. Neste caso, vamos selecionar o ajuste previamente criado neste manual. Com isso temos acesso ao seguinte:

![ajuste de reclassificação selecionado.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao36.png)

### Usando os botões criados

Vamos supor que já tenhamos uma camada no QGIS de rodovias desconhecidas como se pode ver a seguir. É necessário selecionar o tipo de reclassificação:

* `Modo de Aquisição de Feições`: permite que feições sejam adquiridas em tempo real com atributação automática de acordo com o botão selecionado; e
* `Modo de Reclassificação de Feições`: permite que feições previamente criadas em outras camadas sejam reclassificadas (movidas) para outra classe conforme as configurações do botão clicado.

Inicialmente vamos usar o `Modo de Reclassificação de Feições`.

![exemplo do `Modo de Reclassificação de Feições`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao37.png)

Vamos supor que a BR-116 e a RJ-145 são as rodovias presentes na camada. Sendo assim, para reclassificar a BR-116, devemos inicialmente selecionar sua feição, como se pode ver na figura 88.

![selecionando a feição a ser reclassificada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao38.png)

Ao se clicar no botão `BR` a classe correspondente da EDGV será automaticamente carregada no QGIS mostrando a feição já reclassificada como se pode ver na próxima figura.

![resultado da reclassificação.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao39.png)

Repetindo o processo para a RJ-145 chega-se ao resultado visto na figura .Finalizando, é possível ver a tabela de atributos das feições reclassificadas como se pode ver abaixo.

![reclassificando a RJ-145.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao40.png)

O `Modo de Aquisição de Feições` inicia a ferramenta ```Adicionar feição``` e suprime a janela de atributação da feição pois tudo já está definido conforme o botão selecionado. Sendo assim, é possível se adiquirir feições com mais velocidade.

## Criar Moldura

``` diff
- Observação: Para bancos SpatiaLite, em vez de selecionar a conexão, seleciona-se o arquivo SQLite.
```

No vídeo a seguir, há um exemplo de criação de molduras. Para maiores detalhes conceituais existem, abaixo do vídeo, os conceitos relacionados.

[![criando moldura pelo DSG Tools](http://img.youtube.com/vi/sVZNHka-r2g/0.jpg)](http://www.youtube.com/watch?v=sVZNHka-r2g)

A funcionalidade de criar moldura permite a criação de uma área de trabalho para a carta que será trabalhada de acordo com o índice de nomenclatura informado pelo usuário (INOM). É possível, ainda, utilizar o campo MI (mapa índice) ou MIR (mapa índice reduzido). A partir destes códigos, o campo INOM é ajustado automaticamente.

![criação de uma moldura.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao41.png)

A moldura será criada no banco de dados selecionado. No caso do PostGIS, a moldura fica presente na camada `aux_moldura_a` presente no _schema_ público ( `public` ). No caso do SpatiaLite a moldura fica salva diretamente na camada `aux_moldura_a` . 

## Construir estruturas complexas

O próximo vídeo mostra como realizar a manipulação de feições complexas. Em seguida, há definições de conceitos relacionados.

[![criando de feições complexas pelo DsgTools.](http://img.youtube.com/vi/8TqNY5XYg_Q/0.jpg)](http://www.youtube.com/watch?v=8TqNY5XYg_Q)

O plugin DsgTools permite a manipulação de feições complexas. Esta ferramenta pode ser acessada conforme a figura abaixo (além de `Ferramentas DSG` > `Ferramentas de Produção` > `Construir estruturas complexas`).

![acessando a ferramenta de manipulação de feições complexas.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao42.png)

Inicialmente, as camadas que serão trabalhadas devem ser carregadas no QGIS. No campo `Banco de Dados`, seleciona-se o banco de dados a ser utilizado, ratificando-o clicando no botão  `Carrega Bancos`. Um dos bancos de dados listados deve ser selecionado, este banco de dados será utilizado para criar/gerenciar os complexos. Posteriormente uma classe de complexos deve ser selecionada no campo `Classe Complexa` .

![menu `Construir estruturas complexas`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao42_.png)

Com o banco e a classe complexa selecionados, é possível gerenciar (botão  `Gerenciar` ) os complexos.  Neste diálogo é possível criar, remover e atualizar os complexos existentes como se pode ver na figura abaixo.

![criação de feição complexa.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao43.png)

Com a criação (botão `Adicionar Complexo`) e atualização (`Atualizar Tabela`) com sucesso de um complexo é possível que feições sejam associadas a ele. Primeiramente, as feições que se deseja associar devem ser selecionadas. Como, possivelmente, são feições de camadas distintas, recomenda-se o uso da ferramenta `DSG Tools: Seletor Genérico`. O complexo que se deseja associar deve ser selecionado na árvore de complexos presente no diálogo. Posteriormente é necessário clicar o botão  `Associar` . 

![seleção das feições e botão `Associar` destacado.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao43_.png)

O resultado de uma associação feita com sucesso pode ser visto na figura abaixo.

![associação de elementos a uma feição complexa.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao44.png)

 De forma correlata é possível desassociar feições de um complexo selecionando-se a feição primária a ser desassociada e clicando-se no botão `Desassociar`.

Como funcionalidade de inspeção é possível se utilizar o botão  `Aproximar`  para realizar o _zoom_ na feição complexa levando em consideração o retângulo envolvente de todas as feições associadas ao complexo em questão. 

## Linha Cotadora

A linha cotadora permite que sejam atribuídos valores de cota para curvas de nível de maneira simples e eficiente. Para usar a ferramenta ser utilizada o usuário deve clicar no botão  `Linha Cotadora`  diretamente na barra de ferramentas pelo menu `Ferrametas DSG` > `Ferramentas Vetoriais` > `Linha Cotadora`. Também é possível acessar a ferramenta pelo ícone apresentado na figura abaixo.

![acessando a ferramenta `Linha Cotadora`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao45.png)

Ao se clicar no botão da ferramenta, uma nova janela aparecerá na parte inferior da área de desenho do QGIS. Nesta janela o usuário deverá definir qual a camada de curva de nível, qual o campo que deverá ser atualizado e definir o espaçamento das cotas.

![menu da ferramenta `Linha Cotadora`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao46.png)

Abaixo, pode-se ver um exemplo de ajustes para camadas de curvas de nível criadas em bancos pelo DsgTools.

![parâmetros utilizados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao47.png)

Ao se clicar no botão, a ferramenta de linha cotadora estará ativa. Ela funciona de maneira similiar a ferramentas de medição de distâncias. O usuário deve clicar na tela e criar uma linha. A linha é encerrada com o botão direito do mouse. Deve-se ter em consideração que a primeira curva de nível utilizada já deve ter a sua cota definida pelo usuário. Isso ocorre pois a primeira linha é usada como referência para a atualização das outras curvas de nível.

![`Linha Cotadora` sendo aplicada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao48.png)

A partir da cota da primeira linha cruzada pela `Linha Cotadora`, as que são cruzadas têm sua cota atualizada somando-se sempre o espaçamento fornecido à cota da última linha cruzada pela `Linha Cotadora`.

Havendo-se sucesso a seguinte mensagem aparecerá na tela.

![cotas atualizadas com êxito.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao49.png)

## Visualizador de Codelist e Valores

Ferramenta que permite acessar o dicionário de domínios dos atributos das classes, isto é, que contém a "tradução" dos valores associados aos atributos das classes. 

Para tanto, o usuário deve estar com a camada a ser analisada ativa. Após isso, a janela da figura a seguir abrirá e o usuário poderá escolher o atributo a ser traduzido por meio da caixa _dropdown_ destacada.

![dicionário do atributo ```asb_dep_abast_agua_p``` da classe ```situacaofisica```.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao56.png) 

## DSGTools: Seletor Genérico

O `DSGTools: Seletor Genérico` que permite a seleção de feições de camadas visíveis sem a restrição de estar selecionada no QGIS. A ferramenta é acessada por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/generic_selection_button.png).

Funcionalidades:

- selecionar uma ou mais feições, independente de classes; e
- abrir o formulário de atributos de feições.

Comportamento da ferramenta:

- botão esquerdo do mouse: limpa seleção anterior, seleciona feição, e torna ativa a camada da feição selecionada;
- ```Control``` + botão esquerdo do mouse: adiciona feição às feições já selecioanadas;
- botão direito do mouse: abre o formulário de atributos da feição;
- ```Control``` + botão direito do mouse: limpa seleção e torna ativa a camada da feição selecionada; e
- ```Shift``` + clicar, arrastar e soltar o botão direito do mouse: desenha um retângulo, cujas feições interiores a este serão selecionadas.

O comportamento de seleção e abertura de formulários segue a prioridade Ponto > Linha > Polígono, salvo o caso em que já existe a seleção de uma feição de menor prioridade. Quando há a sobreposição de feições, um Menu é aberto especificando a feição em que atuará o respectivo comando e iluminando a feição quando sua linha está sobreposta pelo cursor do mouse.

![menu de contexto aberto para a seleção de feições.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/generic_selection1.png)

## DSGTools: Ferramenta de Inversão de Linhas

Ferramenta criada para a inversão do sentido de linhas. A ferramenta pode ser utilizada por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/flip_line_tool_button.png).

![linha antes da inversão.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/flip_line1.png)

![linha após a inversão.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/flip_line2.png)

## DSGTools: Ferramenta de aquisição com ângulos retos

Com esta ferramenta, pode-se adquirir vértices consecutivos de polígonos que formam segmentos de ângulos retos entre si. Para tanto, o usuário deve estar com a camada a ser analisada ativa e o modo de edição iniciado.

![aquisição de feição com ângulo reto.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao57.png)

Caso haja segmentos não retos na mesma feição, basta segurar a tecla ```CTRL``` que, enquanto estiver pressionada, ignorará o comportamento da feição.

![ângulo não reto em uma feição sendo adquirido com a ferramenta `DSGTools: Ferramenta de aquisição com ângulos retos`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao58.png)

Por fim, finaliza-se a criação de uma feição de forma usual, clicando-se com o botão direito.

![feição adquirida.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao59.png)

## DSGTools: Ferramenta de aquisição de círculos

Tal qual a ferramenta `DSGTools: Ferramenta de aquisição com ângulos retos`, porém esta é utilizada para adquirir feições circulares. Inicia-se com o botão esquerdo do _mouse_, que será o centro do círculo e termina com o botão direito do _mouse_, após mover o mouse até que a feição tome o tamanho desejado. Pode ser utilizada em classes de geometria tipo linha.

## DSGTools: Free Hand Acquisition

Ferramenta que permite a aquisição de feições acompanhando o movimento do mouse sem a necessidade de cliques. Funciona para camadas de primitivas polígono ou linha. Iniciado pelo botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_acquisition_button.png).

IMPORTANTE: para a utilização da ferramenta é necessário que a camada ativa seja do tipo polígono ou linha e que esteja em modo de edição.

![aquisição de feição com a ferramenta `DSGTools: Free Hand Acquisition`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_acquisition1.png)

## DSGTools: Ferramenta de inspeção de feições

Esta ferramente é útil para o operador responsável pela revisão. Ela permite que cada feição de uma camada seja inspecionada em sequência gerando aumento de produtividade. Seu uso é iniciado pelo clique no botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes.png) presente na barra de ferramentas do DsgTools.

Ao clicar no botão será possível ver o seguintes botões: 

![ferramenta `DSGTools: Ferramenta de inspeção de feições`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao50.png)

Ao se definir os parâmetros e clicando-se em ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes2.png) ou ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes3.png) é possível iterar sobre as feições. Também é possível definir a escala de trabalho e o ID da feição manualmente.

## DSGTools: Inspecionar anterior

É o botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes2.png) da ferramenta `DSGTools: Ferramenta de inspeção de feições`.

## DSGTools: Inspecionar próximo

É o botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes3.png) da ferramenta `DSGTools: Ferramenta de inspeção de feições`.

## DSGTools: Ferramenta de Área Mínima

Esta é uma ferramenta voltada para a aquisição vetorial de acordo com a ET-ADGV. Ela permite que o operador defina a escala do produto e defina a área mínima a ser adquirida. Também é possível escolher a forma geométrica que auxiliará o operador (círculo ou quadrado). A ferramenta pode ser acessada pelo seguinte botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_area_minima.png) a imagem presente na barra de ferramentas do DSGTools.

Ao clicar no botão será possível ver o seguintes botões:

![ferramenta `DSGTools: Ferramenta de Área Mínima`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao51.png)

Ao se definir os parâmetros e clicando-se em ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_area_minima.png) é possível ver a forma selecionada sendo desenhada sobre a área de desenho do QGIS. Qualquer feição completamente dentro da forma deve ser adquirida como ponto, caso contrário, deve ser adquirida como área.

Na figura a seguir, vemos um exemplo de uso ao se medir se a construção em questão deve ser adquirida como área ou ponto.

![verificação de construção no terreno.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao52.png)

## DSGTools: Desenhar forma

É o botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_area_minima.png) da ferramenta `DSGTools: Ferramenta de Área Mínima`.

## DSGTools: Ferramenta de Informação de Raster

Ferramenta criada com o intuito de facilitar etapas da produção cartográfica de dados geoespaciais vetoriais com o suporte de insumos do tipo raster. Ela é composta por 3 funcionalidades: `Mostrar Informação de Bandas no Cursor do Mouse`, `Visualizador Dinâmico de Histograma` e o `Capturar Valor do Raster`. Ativável pelo botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/raster_information_tool.png).

## DSGTools: Mostrar Informação de Bandas no Cursor do Mouse

Ferramenta que exibe o valor de banda como *tooltip* de acordo com a posição do *mouse* em *canvas*. No caso de *rasters* com mais de uma banda, apenas o valor da primeira banda é exposto. Ativável por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/band_tooltip_button.png).

![informação de banda sendo mostrada na posição do mouse.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/band_tooltip1.png)

## DSGTools: Visualizador Dinâmico de Histograma

Ferramenta que ajusta a visualização do raster em tela de acordo com o histograma dos *pixels* em tela.  Ativável por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/dynamic_histogram_view_button.png).

![antes de ativar a ferramenta.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/dynamic_histogram_view1.png)

![após de ativar a ferramenta.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/dynamic_histogram_view2.png)

## DSGTools: Capturar Valor do Raster

Adquire feições de primitiva do tipo ponto populando um de seus atributos com o valor de *pixel* do *raster* equivalente à sua posição. Há a possibilidade de definir a precisão do valor a ser capturado de acordo com as configurações em `Options`, menu de configuração de parâmetros do **_DSGTools_**.

![configuração da ferramenta `DSGTools: Capturar Valor do Raster`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/set_point_value_from_raster_options.png)

Para utilizar a ferramenta `DSGTools: Capturar Valor do Raster` deve-se:

1. tornar a camada da qual deseja-se adicionar a feição no ```Painel de Camadas``` do QGIS, de modo a torná-la ativa;
2. ativar a ferramenta por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/set_point_value_from_raster_button.png);
3. clicar no *canvas* para adquirir o ponto; e
4. escolher o campo/atributo alvo da captura de informação de banda.

![escolha do campo "cota" a ser preenchido.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/set_point_value_from_raster1.png)

A ferramenta pode ser utilizada tanto para adquirir um ponto (por meio de um clique em tela), ou (re)atributa um conjunto de pontos que for selecionados dentro de uma *bounding box* criada ao arrastar o mouse e segurando o clique esquerdo do mouse ao se segurar a tecla `Shift`.