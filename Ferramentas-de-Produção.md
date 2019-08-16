As `Ferramentas de Produção` do DSGTools são desenvolvidas considerando as necessidades técnicas das linhas de produção das diversas unidades subordinadas à Diretoria de Serviço Geográfico (DSG).

Em geral, são disponibilizadas ferramentas para a manipulação de geodados vetoriais, embora hajam algumas para _raster_, como `Visualização Dinâmica de Histograma` e `Tooltip de Bandas`.

![ferramentas de produção.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao1.png)

## Ferramenta de Classificação de Feições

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

## Construir estruturas complexas

O próximo vídeo mostra como realizar a manipulação de feições complexas. Em seguida, há definições de conceitos relacionados.

[![criando de feições complexas pelo DsgTools.](http://img.youtube.com/vi/8TqNY5XYg_Q/0.jpg)](http://www.youtube.com/watch?v=8TqNY5XYg_Q)

O plugin DsgTools permite a manipulação de feições complexas. Esta ferramenta pode ser acessada conforme a figura abaixo (além de `DSGTools` > `Ferramentas de Produção` > `Construir estruturas complexas`).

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

## DSGTools: Ferramenta de Aquisição com Ângulos Retos

Com esta ferramenta, pode-se adquirir vértices consecutivos de polígonos que formam segmentos de ângulos retos entre si. Para tanto, o usuário deve estar com a camada a ser analisada ativa e o modo de edição iniciado.

![aquisição de feição com ângulo reto.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao57.png)

Caso haja segmentos não retos na mesma feição, basta segurar a tecla ```CTRL``` que, enquanto estiver pressionada, ignorará o comportamento da feição.

![ângulo não reto em uma feição sendo adquirido com a ferramenta `DSGTools: Ferramenta de aquisição com ângulos retos`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao58.png)

Por fim, finaliza-se a criação de uma feição de forma usual, clicando-se com o botão direito.

![feição adquirida.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao59.png)

## DSGTools: Ferramenta de Aquisição de Círculos

Tal qual a ferramenta `DSGTools: Ferramenta de aquisição com ângulos retos`, porém esta é utilizada para adquirir feições circulares. Inicia-se com o botão esquerdo do _mouse_, que será o centro do círculo e termina com o botão direito do _mouse_, após mover o mouse até que a feição tome o tamanho desejado. Pode ser utilizada em classes de geometria tipo linha.

## DSGTools: Ferramenta de Aquisição à Mão Livre

Ferramenta que permite a aquisição de feições acompanhando o movimento do mouse sem a necessidade de cliques. Funciona para camadas de primitivas polígono ou linha. Iniciado pelo botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_acquisition_button.png).

IMPORTANTE: para a utilização da ferramenta é necessário que a camada ativa seja do tipo polígono ou linha e que esteja em modo de edição.

![aquisição de feição com a ferramenta `DSGTools: Ferramenta de Aquisição à Mão Livre`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_acquisition1.png)

## DSGTools: Ferramenta de Reshape à Mão Livre

Tal qual a `Ferramenta de Aquisição à Mão Livre`, `Ferramenta de Reshape à Mão Livre` se baseia no movimento do mouse, porém com o objetivo de **alterar** a geometria das feições que cruza.

Ativada por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_reshape_button.png), ele possui dois comportamentos:

>1. quando não existe feição selecionada na camada ativa e em edição, TODAS as feições cruzadas serão modificadas; e
>2. quando existe ao menos uma feição selecionada na camada ativa e em modo de edição, SOMENTE feições selecionadas serão alteradas (e.g. caso a geometria desenhada cruze feições não selecionadas da camada em trabalho, estas NÃO serão modificadas).

IMPORTANTE: para a utilização da ferramenta é necessário que a camada ativa seja do tipo polígono ou linha e que esteja em modo de edição.

![antes (a) e depois (b) do uso da `DSGTools: Ferramenta de Reshape à Mão Livre`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_reshape1.png)

## DSGTools: Toggle Labels Visibility

Por meio da `DSGTools: Toggle Labels Visibility`, pode-se, rapidamente, alternar a visibilidade de _labels_ das camadas do canvas.

Dispõe-se de 3 modos:

1. alternar a visibilidade para TODAS as camadas registradas no canvas (por meio do ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/toggleAllLabels.png));
2. alternar a visibilidade para o conjunto de camadas selecionadas no canvas (por meio do ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/toggleSelectedLayersLabel.png)); e
3. alternar a visibilidade para SOMENTE a camadas ativa no canvas (por meio do ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/toggleActiveLayerLabel.png)).

## DSGTools: Ferramenta de Área Mínima

Esta é uma ferramenta voltada para a aquisição vetorial de acordo com a ET-ADGV. Ela permite que o operador defina a escala do produto e defina a área mínima a ser adquirida. Também é possível escolher a forma geométrica que auxiliará o operador (círculo ou quadrado). A ferramenta pode ser acessada pelo seguinte botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_area_minima.png) a imagem presente na barra de ferramentas do DSGTools.

Ao clicar no botão será possível ver o seguintes botões:

![ferramenta `DSGTools: Ferramenta de Área Mínima`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao51.png)

Ao se definir os parâmetros e clicando-se em ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_area_minima.png) é possível ver a forma selecionada sendo desenhada sobre a área de desenho do QGIS. Qualquer feição completamente dentro da forma deve ser adquirida como ponto, caso contrário, deve ser adquirida como área.

Na figura a seguir, vemos um exemplo de uso ao se medir se a construção em questão deve ser adquirida como área ou ponto.

![verificação de construção no terreno.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao52.png)

## DSGTools: Desenhar forma

É o botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_area_minima.png) da ferramenta `DSGTools: Ferramenta de Área Mínima`.

## DSGTools: Ferramenta de inspeção de feições

Esta ferramente é útil para o operador responsável pela revisão. Ela permite que cada feição de uma camada seja inspecionada em sequência gerando aumento de produtividade. Seu uso é iniciado pelo clique no botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes.png) presente na barra de ferramentas do DsgTools.

Ao clicar no botão será possível ver o seguintes botões: 

![ferramenta `DSGTools: Ferramenta de inspeção de feições`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao50.png)

Ao se definir os parâmetros e clicando-se em ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes2.png) ou ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes3.png) é possível iterar sobre as feições. Também é possível definir a escala de trabalho e o ID da feição manualmente.

## DSGTools: Inspecionar anterior

É o botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes2.png) da ferramenta `DSGTools: Ferramenta de inspeção de feições`.

## DSGTools: Inspecionar próximo

É o botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes3.png) da ferramenta `DSGTools: Ferramenta de inspeção de feições`.

## DSGTools: Ferramenta de Informações de Raster

Ferramenta criada com o intuito de facilitar etapas da produção cartográfica de dados geoespaciais vetoriais com o suporte de insumos do tipo raster. Ela é composta por 3 funcionalidades: `_Tooltip_ de Bandas`, `Visualização Dinâmica de Histograma` e o `Definir Valor de Ponto`. Ativável pelo botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/raster_information_tool.png).

## DSGTools: _Tooltip_ de Bandas

Ferramenta que exibe o valor de banda como *tooltip* de acordo com a posição do *mouse* em *canvas*. No caso de *rasters* com mais de uma banda, apenas o valor da primeira banda é exposto. Ativável por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/band_tooltip_button.png).

![informação de banda sendo mostrada na posição do mouse.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/band_tooltip1.png)

## DSGTools: Visualização Dinâmica de Histograma

Ferramenta que ajusta a visualização do raster em tela de acordo com o histograma dos *pixels* em tela.  Ativável por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/dynamic_histogram_view_button.png).

![antes de ativar a ferramenta.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/dynamic_histogram_view1.png)

![após de ativar a ferramenta.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/dynamic_histogram_view2.png)

## DSGTools: Definir Valor de Ponto

Adquire feições de primitiva do tipo ponto populando um de seus atributos com o valor de *pixel* do *raster* equivalente à sua posição. Há a possibilidade de definir a precisão do valor a ser capturado de acordo com as configurações em `Options`, menu de configuração de parâmetros do **_DSGTools_**.

![configuração da ferramenta `DSGTools: Definir Valor de Ponto`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/set_point_value_from_raster_options.png)

Para utilizar a ferramenta `DSGTools: Definir Valor de Ponto` deve-se:

1. tornar a camada da qual deseja-se adicionar a feição no ```Painel de Camadas``` do QGIS, de modo a torná-la ativa;
2. ativar a ferramenta por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/set_point_value_from_raster_button.png);
3. clicar no *canvas* para adquirir o ponto; e
4. escolher o campo/atributo alvo da captura de informação de banda.

![escolha do campo "cota" a ser preenchido.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/set_point_value_from_raster1.png)

A ferramenta pode ser utilizada tanto para adquirir um ponto (por meio de um clique em tela), ou (re)atributa um conjunto de pontos que for selecionados dentro de uma *bounding box* criada ao arrastar o mouse e segurando o clique esquerdo do mouse ao se segurar a tecla `Shift`.
