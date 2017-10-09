O DsgTools está construindo um conjunto de ferramentas de produção que possam auxiliar os usuários em suas atividades de produção de geoinformação. Abaixo é possível acessar a primeira ferramenta disponível. A ferramenta de reclassificação de feições.

![Ferramentas de Produção no DSG Tools](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao1.png)

## Realizar Validação de Banco de Dados

As ferramentas de validação atualmente disponíveis são capazes de identificar e resolver diversos problemas geométricos que ocorrem no processo de produção de geoinformação vetorial. Essas ferramentas são um primeiro passo na garantia da qualidade geométrica. Elas podem ser acessadas pelo menu principal ou pelo botão ![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/botao.png). Nos itens seguintes será mostrado o objetivo de cada ferramenta e como usá-las.

### Visão Geral

O primeiro passo para usar as ferramentas de validação é selecionar o banco de dados EDGV que se deseja validar geometricamente. Isso se faz clicando no botão "Abrir" como se pode ver na figura 55.

![escolhendo um banco](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao2.png)

Com a seleção do banco de dados desejado é possível ver a lista de processos disponíveis. Atualmente existem 20 processos disponíveis. Na próxima seção serão analisados, em detalhes, cada um desses processos.

### Processos Disponíveis

Todos os processos funcionam em todas as camadas existente no banco de dados selecionado. Existem processos de identificação de erros e processos de correção de erros.

Os processos de identificação apenas levantam flags (erros marcados para posterior análise do operador) enquanto que os processos de correção executam modificações nas camadas, deixando-as em modo edição para posterior análise do operador. Caso tudo esteja conforme o esperado, o operador pode salvar as modificações e prosseguir com a validação.

A figura seguinte mostra os processos disponíveis e o botão para rodar os processos em destaque.

![processos disponíveis](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao3.png)

Todos os processos necessitam de parâmetros para serem executados, eles são diferentes de acordo com cada processo a menos da seleção de classes. Os processos podem ser rodados em apenas um conjunto de classes, permitindo ao usuário do DSGTools mais rapidez na correção de problemas específicos de uma dada classe.

__Colar camada em camada__

Este processo atrai uma camada para outra camada, ou seja, funciona entre camadas. Este processo é util para garantir a resolução de problemas de sobreposição e vazios (gaps) entre as camadas selecionadas. O processo necessita que uma classe seja determinada como referência, desta forma todas as feições da outra classe serão atraídas para a referência. A figura abaixo mostra problemas de vazio entre camadas.

![problemas de gap e sobreposição](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao4.png)

Para resolver este problema o processo será rodado com os parâmetros presentes na figura abaixo.

![parâmetros do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao5.png)

O resultado pode ser visto na figura abaixo.

![problema resolvido](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao6.png)

__Colar geometrias__

Processo que usa o GRASS de forma semelhante ao "Limpar geometrias", porém ele apenas executa o snap. Este processo funciona dentro de uma camada e não entre camadas. Na figura abaixo podemos ver uma geometria com erro de aquisição.

![geometria com erro](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao7.png)

Após rodar o processo o resultado é o seguinte com os parâmetros da figura 61 temos o resultado apresentado na figura 62.

![parâmetros do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao8.png)

![geometria após o Colar (Snap)](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao9.png)

__Colar linhas na moldura__

O processo de colar linhas na moldura prolonga linhas e faz o snap das mesmas para a moldura do produto. O processo densifica a moldura criando novos vértices nela que são usados no processo de fechamento de áreas usado no processo "Fechar polígonos de Cobertura Terrestre". Da mesma forma como o processo de identificação de linhas pequenas é necessário que o operador informe a tolerância para o processo e as classes que serão processadas no diálogo mostrado abaixo.

![parâmetros do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao10.png)

O funcionamento do processo trabalha em situações como a presente na figura 64.

![funcionamento do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao11.png)

Gerando o resultado presente na figura 65.

![resultado do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao12.png)

__Colar na grade__

Este processo funciona com o uso da função ST_SnapToGrid do PostGIS, que cola todos os pontos da geometria num grid regular. O objetivo desta ferramenta é ajustar a precisão das coordenadas. Ele é essencial para que os processamentos topológicos corretamente, para garantir que, por exemplo, duas geometrias se toquem de fato.

Sem o uso desse processo, mesmo que duas geometrias teoricamente se toquem (por terem sido adquiridas com o snap do QGIS ligado), não é possível obter o resultado esperado de uma relação de "toca" por exemplo.

Resumindo, esse processo deve ser rodado para, por exemplo, transformar uma coordenada com 17 casas decimais para uma coordenada com apenas 3 casa decimais (ficando limitada aos milímetros, o que é suficiente).

Os parâmetros desse processo são os presentes na figura abaixo.

![parâmetros do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao13.png)

__Desagregar geometrias__

Esse processo separa multigeometrias facilitando o processamento das mesmas pelo banco de dados. Ou seja, caso se tenha um arquipélago com um único ID no banco de dados, eles serão separados criando um ID para cada ilha componente do arquipélago.

__Fechar polígonos de Cobertura Terrestre__

Para este processo funcionar é necessário que já haja uma configuração de cobertura terrestra já existente para o banco de dados selecionado. O processo de configuração de cobertura terrestre pode ser visto em Cobertura Terrestre.

O processo funciona realizando a criação de polígonos delimitados por feições lineares conforme estipulado na configuração de cobertura terrestre. Para cada área criada é feita a verificação da existência ou não de centróides (feições pontuais que contém os atributos da área delimitada). Caso haja apenas um centróide todos os atributos são copiados para a classe correspondente, finalizando a criação do polígono componente da cobertura terrestre. Caso não haja centróide ou haja centróides conflitantes em uma mesma área há a criação de flags para posterior intervenção do operador.

A figura 67 mostra um exemplo de uso da ferramenta.

![comparativo antes e depois do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao14.png)

__Forçar validade de geometrias__

![comparativo antes e depois do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao15.png)

Esse processo funciona com o uso da função ST_MakeValid do PostGIS. Ele roda em todas as feições levantadas pelo processo "Identificar geometrias inválidas". A figura 68 mostra o antes e depois do processo para um caso de auto interseção.

![comparativo antes e depois do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao16.png)

__Identificar geometrias duplicadas__

Processo que identifica geometrias repetidas no banco de dados. Para cada geometria duplicada é levantada uma flag.

__Identificar geometrias inválidas__

Este processo funciona com o uso da função ST_IsValid do PostGIS. Sendo assim, polígonos com auto interseção ou conforme os presentes na figura 69 são inválidos e, portanto, identificados por meio de flags.

![comparativo antes e depois do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao17.png)

__Identificar geometrias não simples__

O processo funciona gerando flags para geometrias não simples. O conceito pode ser visto na figura 70 onde os elementos (b) e (d) são não simples e os elementos (a) e (c) são simples.

![comparativo antes e depois do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao17.png)

__Identificar linhas pequenas__

Este processo funciona de maneira simples, ele apenas identifica, de acordo com um comprimento limite, linhas pequenas e levanta flags para cada uma delas.

__Identificador de vértices próximos a arestas__

Este processo necessita da entrada de uma tolerância pelo operador para identificar os vértices que são considerados errôneos por estarem muito próximo a arestas. A entrada da tolerância é feita por meio da janela da figura 71 que é mostrada ao operador no momento da execução do processo.

![parâmetros do processo Vértices Próximos a Arestas](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao18.png)

O funcionamento pode ser exemplificado com o uso da feição mostrada na figura 72. O vértice em destaque com o quadrado amarelo será identificado e levantado como flag por estar a uma distância menor que a tolerância da aresta presente logo abaixo dele.

![funcionamento do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao19.png)

__Identificar áreas pequenas__

Processo que funciona exatamente como o "Identificar linhas pequenas", porém a tolerância usada é a área mínima a ser usada.

__Identificar ângulos fora de limites__

Este processo funciona identificando vértices de feições do tipo linha e área que formam ângulos fora de um limite pré-estabelecido. Este limite deve ser entrado pelo operador no momento de execução do processo. Na figura 73 pode-se ver a entrada do valor de 10° como limite.

![parâmetros do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao20.png)

Considere que as feições analisadas são conforme a figura 74.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao21.png)

Quando finalizado, o processo levantará flags para posterior intervenção do operador marcando os vértices mostrados na figura 75.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao22.png)

__Limpar geometrias__

Este processo funciona com o uso do GRASS, executando os seguintes passos:

- carregamento na estrutura do GRASS com o uso do snap conforme os parêmetros informados pelo operador;
- quebra de linhas/limites em interseções e também quebra de linhas/limites que formam um loop colapsado;
- remoção de pequenos ângulos (tão pequenos que são medidos como 0°); e
- remoção de pontas soltas.

Resumindo, problemas como os presentes na figura 76 são resolvidos automaticamente gerando os resultados presentes na figura 77.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao23.png)

__Limpeza Topológica__

Este processo é muito semelhante ao processo Limpar geometrias, porém este processo funciona com a criação de uma camada unificada, para que faça uso da topologia do GRASS, que será usada para executar a limpeza conforme descrita no processo Limpar geometrias.

Os efeitos do processo podem ser vistos na figura a seguir, que representa o estado inicial das camadas selecionadas.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao24.png)

Abaixo pode-se ver os parâmetros usados neste exemplo.

![parâmetros do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao25.png)

Sendo assim, se constata que este processo é muito útil a valioso para se trabalhar com o conceito de cobertura terrestre.

__Remover feições duplicadas__

Processo de remoção que funciona usando as flags levantadas pelo processo "Identificar geometrias duplicadas".

__Remover geometrias vazias__

Este processo é simples, ele funciona removendo feições cuja as geometrias são nulas. Ao término do processo é possível ver em detalhes quantas feições foram removidas abrindo-se o log de mensagens do QGIS.

__Remover linhas pequenas__

Este processo funciona removendo feições a partir das flags levantadas pelo processo "Identificar linhas pequenas".

__Remover áreas pequenas__

Este processo funciona removendo feições a partir das flags levantadas pelo processo "Identificar áreas pequenas".

__Simplificação Douglas Peucker Topológica__

Este processo permite que o algoritmo de simplificação Douglas Peucker seja executado de maneira topólogica em múltiplas camadas. Todas as camadas selecionadas são unificadas para formarem uma única estrutura topológica antes da execução do algoritmo. Esta unificação permite que a simplificação não gere problemas de sobreposição ou vazios entre as camadas selecionadas. Na figura abaixo é possível ver um exemplo de camadas antes da execução do algoritmo.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao26.png)

Os parâmetros para a execução desse processo são os presentes mostrados na figura abaixo.

![parâmetros do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao27.png)

No caso da figura mostrada anteriormente, o resultado é o visto na figura a seguir.

![resultado do processo](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao28.png)

__Verificador de regras espaciais__

Este processo necessita de uma configuração de regras topológicas para funcionar. Essa definição de regras é feita por meio da aba "Regras" na Caixa de ferramentas de validação. O acesso ao editor de regras é feito por meio do botão "Mostrar editor de regras espaciais". Ao se clicar nesse botão o diálogo presente na figura 78 será mostrado.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao28.png)

A edição de regras é bem simples, tudo é feito a partir de seleções nos campos mostrados na figura 79.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao29.png)

Ao fim da seleção dos valores de "Camada #1", "Necessidade", "Predicado espacial", "Camada #2" e "Cardinalidade" deve-se clicar em "Inserir Regra" para adicioná-la a lista de regras já existentes. Da mesma forma, é possível remover regras clicando-se em uma já existente e posteriormente clicando em "Remover Regra". Ao término do processo deve-se clicar em "Ok" para salvar a configuração de regras.

Agora resta ao operador rodar o processo para que sejam levantadas flags para cada erro levantado no verificação das regras.

__Reforçador de Regras Espaciais__

O reforçador de regras espaciais roda em tempo real testando as regras de relacionamento topológico para a camada corrente que está em modo edição no QGIS. Este processo funciona como o "Verificador de regras espaciais", porém gera flags em tempo real. O reforçador foi implementado tendo em vista que existe ferramenta semelhante no Gothic e, segundo os operadores entrevistados, este processo é muito útil na validação de uma carta.

A ativação do reforçador é feita por meio da aba "Regras" ao clicar-se em "Iniciar/Parar Reforçador de Regras Espaciais" como se pode ver na figura 80.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao30.png)

A partir da ativação do reforçador, cada evento de edição na camada executado pelo operador vai disparar os testes topológicos e, caso haja erros, serão levantadas flags.

### Verificando as flags levantadas pelos processos

A aba "Flags" possui a tabela de flags levantada por cada processo de validação para o banco de dados selecionado. Na figura 81 vemos um exemplo de flags levantadas para o processo "Identificador de vértices próximos a arestas"

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao31.png)

Na tabela de flags é possível ver a classe onde foi levantada a flag, o id da feição que deu origem a flag, a motivo da flag ter sido levantada, uma coluna que futuramente será usada para marcar se a flag já foi corrigida pelo operador e a dimensão da flag (ponto – 0, linha – 1, área – 2).

Para visitar a flag para inspeção do operador basta que seja clicado o botão direito do mouse em uma das flags para ver um menu com a opção "Zoom para a flag" como se pode ver na figura 82. Isso irá carregar a camada de flags e centralizará a visualização do QGIS na flag selecionada exatamente como se pode ver na figura 82.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao32.png)

### Histórico de Validação

O histórico permite ao operador verificar todas as execuções de processos de validação informando nome do processo, o log do processo, o estado do processo ao término da execução e a data/hora do processo. O histórico é acessado pelo botão "Abrir Histórico" presenta na aba "Processos". A figura 83 mostra um exemplo de histórico.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao33.png)

## Ferramenta de (Re)Classificação de Feições

### Criando uma configuração de reclassificação

[Vide Criar Ajuste](https://github.com/lcoandrade/DsgTools/wiki/Cat%C3%A1logo-de-Servidores#ajustes-de-reclassifica%C3%A7%C3%A3o)

### Utilizando um ajuste de reclassificação

Ao se iniciar a ferramenta se tem acesso ao seguinte diálogo.

![janela inicial do reclassificador](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao34.png)

O primeiro passo é selecionar o banco de dados para se usar o reclassificador. Com isso feito é possível ter acesso ao diálogo abaixo. Clicando-se na área em destaque é possível minimizar o seletor de bancos de dados.

![banco selecionado](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao35.png)

O pŕoximo passo é selecionar ou criar um ajuste de reclassificação. O Botão Ajustar permite que se crie um ajuste conforme já abordado neste manual. Sendo assim, partiremos para a seleção de um ajuste. Para tanto, basta clicar em Selecionar configuração gravada (opcional). No caso vamos selecionar o ajuste previamente criado neste manual. Com isso temos acesso ao seguinte:

![ajuste de reclassificação selecionado](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao36.png)

### Usando os botões criados

Vamos agora usar a configuração de reclassificação que criamos. Vamos supor que já tenhamos uma camada no QGIS de rodovias desconhecidas como se pode ver na figura 87. Agora é necessário selecionar o tipo de reclassificação:

* Modo de aquisição de feições: permite que feições sejam adquiridas em tempo real com atributação automática de acordo com o botão selecionado; e
* Modo de Reclassificação de Feições: permite que feições previamente criadas em outras camadas sejam reclassificadas (movidas) para outra classe conforme as configurações do botão clicado.

Inicialmente vamos usar o Modo de Reclassificação de Feições.

![exemplo do Modo de Reclassificação de Feições](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao37.png)

Vamos supor que a BR-116 e a RJ-145 são as rodovias presentes na camada. Sendo assim, para reclassificar a BR-116, devemos inicialmente selecionar sua feição, como se pode ver na figura 88.

![selecionando a feição a ser reclassificada](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao38.png)

Ao se clicar no botão BR a classe correspondente da EDGV será automaticamente carregada no QGIS mostrando a feição já reclassificada como se pode ver na figura 89.

![resultado da reclassificação](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao39.png)

Repetindo o processo para a RJ-145 chega-se ao resultado visto na figura .Finalizando, é possível ver a tabela de atributos das feições reclassificadas como se pode ver na figura 90.

![reclassificando a RJ-145](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao40.png)

O Modo de Aquisição de Feições inicia a ferramenta "Adicionar feição" e suprime a janela de atributação da feição pois tudo já está definido conforme o botão selecionado. Sendo assim, é possível se adiquirir feições com mais velocidade.

## Criar Moldura

``` diff
- Observação: Em caso de se usar BD Spatialite, em vez de selecionar a conexão, é feita a seleção do arquivo SQLite.
```

Aqui é possível ver um vídeo mostrando como realizar a criação de molduras. Para maiores detalhes conceituais existem, abaixo do vídeo, os conceitos relacionados.

[![criando moldura pelo DSG Tools](http://img.youtube.com/vi/sVZNHka-r2g/0.jpg)](http://www.youtube.com/watch?v=sVZNHka-r2g)

A funcionalidade de criar moldura permite a criação de uma área de trabalho para a carta que será trabalhada de acordo com o índice de nomenclatura informado pelo usuário (INOM). É possível ainda utilizar o campo MI (mapa índice) ou MIR (mapa índice reduzido). Da mesma forma é possível utilizar o campo MIR (mapa índice reduzido) para que automaticamente o campo INOM seja ajustado.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao41.png)

O banco de dados selecionado será utilizado para a criação da moldura. No caso do PostGIS a moldura fica presente na camada `aux_moldura_a` presente no schema público ( `public` ). No caso do Spatialite a moldura fica salva diretamente na camada `aux_moldura_a` . 

## Construir Estruturas Complexas

``` diff
- Observação: Esta ferramenta não é acessada pela aba "DSG Tools" no QGIS. Caso este menu não esteja aberto, marcar a caixa `Complexo` no menu `Exibir` -> `Painéis`. 
```

Aqui é possível ver um vídeo mostrando como realizar a manipulação de feições complexas. Para maiores detalhes conceituais existem, abaixo do vídeo, os conceitos relacionados.

[![criando de feições complexas pelo DSG Tools](http://img.youtube.com/vi/8TqNY5XYg_Q/0.jpg)](http://www.youtube.com/watch?v=8TqNY5XYg_Q)

O plugin DSG Tools permite a manipulação de feições complexas. Todo o procedimento é feito pelo uso da janela presente no canto inferior esquerdo da janela principal do QGIS. Para que esta funcionalidade seja melhor aproveitada é recomendado que seja instalado o plugin Multiple Layer Selection que permite que feições presentes em diversas camadas sejam selecionadas caso estejam sendo desenhadas no canvas do QGIS independente de seleção de camadas. 

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao42.png)

< REVISÃO!!! >
Inicialmente as camadas que serão trabalhadas devem ser carregadas no QGIS com o uso do Carrega por Classe ou do Carrega por Categoria. Os bancos de dados referentes às camadas carregadas serão listados no campo  `Banco de Dados`  ao se clicar no botão  `Carrega Bancos` . Um dos bancos de dados listados deve ser selecionado, este banco de dados será utilizado para criar/gerenciar os complexos. Posteriormente uma classe de complexos deve ser selecionada no campo `Classe Complexa` .

Com o banco e a classe complexa selecionados é possível gerenciar (botão  `Gerenciar` ) os complexos. Neste diálogo é possível criar, remover e atualizar os complexos existentes como se pode ver na figura abaixo.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao42.png)

Com a criação/atualização com sucesso de um complexo é possível que feições sejam associadas a ele. Primeiramente as feições que se deseja associar devem ser selecionadas. O complexo que se deseja associar deve ser selecionado na árvore de complexos presente no diálogo. Posteriormente é necessário clicar o botão  `Associar` . 

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao43.png)

O resultado de uma associação feita com sucesso pode ser visto na figura abaixo.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao44.png)

 De forma correlata é possível desassociar feições de um complexo clicando-se no botão  `Desassociar` .

Como funcionalidade de inspeção é possível se utilizar o botão  `Aproximar`  para realizar o zoom na feição complexa levando em consideração o retângulo envolvente de todas as feições associadas ao complexo em questão. 

## Linha Cotadora

A linha cotadora permite que sejam atribuídos valores de cota para curvas de nível de maneira simples e eficiente. Para usar a ferramenta ser utilizada o usuário deve clicar no botão  `Linha Cotadora`  diretamente na barra de ferramentas pelo menu  `Ferrametas DSG-Ferramentas Vetoriais-Linha Cotadora` . Também é possível acessar a ferramenta pelo ícone apresentado na figura abaixo.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao45.png)

Ao se clicar no botão da ferramenta uma nova janela aparecerá na parte inferior da área de desenho do QGIS. Nesta janela o usuário deverá definir qual a camada de curva de nível, qual o campo que deverá ser atualizado e definir o espaçamento das cotas.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao46.png)

Abaixo pode-se ver um exemplo de ajustes para camadas de curvas de nível criadas em bancos pelo DsgTools.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao47.png)

Ao se clicar no botão, a ferramenta de linha cotadora estará ativa. Ela funciona de maneira similiar a ferramentas de medição de distâncias. O usuário deve clicar na tela e criar uma linha. A linha é encerrada com o botão direito do mouse. Deve-se ter em consideração que a primeira curva de nível utilizada já deve ter a sua cota definida pelo usuário. Isso ocorre pois a primeira linha é usada como referência para a atualização das outras curvas de nível.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao48.png)

Havendo sucesso a seguinte mensagem aparecerá na tela.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao49.png)

## Visualizador de Codelist e Valores

< PÁGINA AUSENTE >

## Ferramenta de Área Mínima

Esta é uma ferramenta voltada para a aquisição vetorial de acordo com a ET-ADGV. Ela permite que o operador defina a escala do produto e defina a área mínima a ser adquirida. Também é possível escolher a forma geométrica que auxiliará o operador (círculo ou quadrado). A ferramenta pode ser acessada pelo seguinte botão ![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/botao_area_minima.png) a imagem presente na barra de ferramentas do DSGTools.

Ao clicar no botão será possível ver o seguintes botões:

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao50.png)

Ao se definir os parâmetros e clicando-se em ![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/botao_area_minima.png) é possível ver a forma selecionada sendo desenhada sobre a área de desenho do QGIS. Qualquer feição completamente dentro da forma deve ser adquirida como ponto, caso contrário, deve ser adquirida como área. Na figura é possivel ver um exemplo de parâmetros. 

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao51.png)

Na figura vemos um exemplo de uso ao se medir se a construção em questão deve ser adquirida como área ou ponto.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao52.png)

## Ferramenta de Inspeção de Feições

 Esta ferramente é útil para o operador responsável pela revisão. Ela permite que cada feição de uma camada seja inspecionada em sequência gerando aumento de produtividade. Seu uso é simples e apenas necessita que o operador clique no botão ![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes.png) presente na barra de ferramentas do DSGTools.

Ao clicar no botão será possível ver o seguintes botões: 

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao53.png)

Ao se definir os parâmetros e clicando-se em ![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes2.png) ou ![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes3.png) é possível iterar sobre as feições. Também é possível definir a escala de trabalho e o ID da feição manualmente, assim como iterar somente sobre as feções selecionadas da camada atual. 

## Ferramenta de Gerência de Estilo

 Esta ferramenta é útil para alterar os estilos que estão em uso em um dado banco de dados. Funciona de maneira simples e pode ser inicialmente acessada por meio do botão ![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/botao_gerencia_estilo.png) . Ao clicar no botão será possível ver o seguinte:

Ao clicar no botão será possível ver o seguintes botões:

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao54.png)

Inicialmente o usuário deve selecionar o banco de dados no qual deseja gerenciar estilos por meio do botão Selecione o Banco de Dados. Caso seja necessário, é possível atualizar a lista de bancos por meio do botão ![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/botao_gerencia_estilo2.png). Após a seleção do banco estar concluída resta selecionar o estilo desejado ao se clicar no botão Selecionar estilo. Isto pode ser visto na figura seguinte.

![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/producao55.png)

Posteriormente, para finalizar, basta clicar em ![](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/6-ferramenta_de_producao/botao_gerencia_estilo3.png) para atualizar a renderização dos novos estilos no QGIS. 