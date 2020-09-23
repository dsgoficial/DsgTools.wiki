As `Ferramentas de Produção` do DSGTools são desenvolvidas considerando as necessidades técnicas das linhas de produção das diversas unidades subordinadas à Diretoria de Serviço Geográfico (DSG).

Em geral, são disponibilizadas ferramentas para a manipulação de geodados vetoriais, embora hajam algumas para _raster_, como `Visualização Dinâmica de Histograma` e `Tooltip de Bandas`.

![ferramentas de produção.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao1.png)

## Ferramenta de feição customizada

### Criando uma configuração de reclassificação

Esta ferramenta permite criar ou reclassificar feições com atributos predefinidos.

![ajustes de reclassificação.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/reclass1.png)

A ferramenta é dividida em partes, quais sejam:

1. **Modo**: Define se a ferramenta funcionará no modo de aquisição ou reclassificação de feições
2. **Seleção de camadas**: Define se a ferramenta funcionará apenas para a camada ativa ou para todas as camadas
3. **Seleção de perfil de botões**: Permite escolher qual conjunto de botões será usado
4. **Importação**: Importa definição de botões salvo anteriormente em arquivo
5. **Exportação**: Salva o perfil atual em arquivo
6. **Editar perfil**: Abre a janela de edição para alterar qualquer opção dos botões no perfil atual
7. **Criar perfil**: Abre a janela de criação de um novo perfil
8. **Apagar perfil**: Remove o perfil atual
9. **Filtro**: Utilização de um filtro para rápida localização de um botão no perfil
10. **Tamanho do botão**: Seleciona o tamanho do botão que aparecerá na próxima janela, visa identificar melhor cada botão.

Para iniciar uma nova configuração o usuário deve inicialmente clicar no botão de criação de perfil, conforme mostrado na figura anterior. Ao clicar no botão, a janela de criação se abrirá:

![criacao de perfil](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/reclass2.png)

1. **Nome do perfil**: Define o nome do perfil sendo configurado
2. **Descrição**: Permite que seja escrita uma breve descrição do que o perfil faz
3. **Atalhos dinâmicos**: Caso este caixa seja marcada, os botões, na ordem que aparecem na janela logo abaixo, serão atribuídos às teclas \1 a \9
4. **Ordem dos botões**: Todos os botões do perfil ficam nessa área, também pode ser definida a ordem dos botões
5. **Importação / Exportação**: Permite importar / exportar os botões do perfil
6. **Seleção de botão**: Define o botão que está sendo editado
7. **Salvar botão**: Salva as mudanças feitas no botão em edição
8. **Restaurar mudanças**: Desfaz as mudanças feitas no botão em edição (restaura as opção que não foram salvas, caso tenham sido salvas, nao há retorno)
9. **Criar novo botão**: Cria um novo botão vazio para ser configurado
10. **Apagar botão**: Remove o botão em edição

Ao criar um novo botão ou editar um já existente as opções abaixo são habilitadas, permitindo configurar / editar o botão:

11. **Nome do botão**: Define o nome que será exibido para o botão
12. **Ferramenta de aquisição**: Define se a ferramenta que será usada para aquisição de novas feiçoes, podendo ser "Ferramenta Padrão do QGIS", "Ferramenta de Aquisição à Mão Livre", "Ferramento de Aquisição de Círculos" ou "Ferramenta de Aquisição com Ângulos Retos"
13. **Atribuir cor**: Define a cor do botão
14. **Dica de uso**: Permite definir um curto texto que será exibido quando o usuário passar o mouse em cima do botão
15. **Categoria**: Permite definir uma categoria para o botão. Botões serão agrupados conforme sua categoria
16. **Editar perfil**: Abre a janela de edição para alterar qualquer opção dos botões no perfil atual
17. **Atalho**: Define tecla de atalho para o botão
18. **Abrir formulário após digitalizar**: Caso seja marcada, o formulário para preenchimentos de atributos será aberto após a digitalização da nova feição (aplicável apenas ao modo de aquisição de feições)
19. **Camada**: Define a camada na qual o botão irá criar / reclassificar feições. Após escolher a camada, a janela de baixo será habilitada, permitindo quais atributos poderão ser modificados pelo usuário e seus valores padrão

Ao finalizar a configuração do perfil, os botões aparecem na tela, agrupados pelas categorias definidas (caso tenham sido criadas).

![final da criacao.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/reclass3.png)


### Usando os botões criados

Vamos supor que já tenhamos uma camada no QGIS de rodovias desconhecidas como se pode ver a seguir. É necessário selecionar o modo da ferramenta:

* `Aquisição de Feições`: permite que feições sejam adquiridas em tempo real com atributação automática de acordo com o botão selecionado; e
* `Reclassificar`: permite que feições previamente criadas em outras camadas sejam reclassificadas (movidas) para outra classe conforme as configurações do botão clicado.

Inicialmente vamos usar o `Reclassificar`.

Vamos supor que dos trechos de drenagem presentes na imagem, um tem regime temporário e o outro permanente. Para reclassificação foram criados dois botões, um para regime temporário e outro para regime permanente.

![selecionando a feição a ser reclassificada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao38.png)

Para reclassificar, basta selecionar a feição que se deseja modificar e clicar no botão desejado. Na figura, uma das feições é selecionada e, em seguida, é usado o botão  `temp`

![resultado da reclassificação.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao39.png)

Repetindo o processo para o outro trecho, usando o botão  `perm`  chega-se ao resultado visto na figura. É possível ver a tabela de atributos das feições reclassificadas como se pode ver abaixo.

![reclassificando trecho](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao40.png)

O `Modo de Aquisição de Feições` inicia a ferramenta de criação de aquisição definida na criação do botão, a janela de atributação apenas aparecerá caso tenha sido marcada a opção  `Abrir formulário após digitalizar`  durante a configuração do botão.

## Linha Cotadora

A linha cotadora permite que sejam atribuídos valores de cota para curvas de nível de maneira simples e eficiente. Para a ferramenta ser utilizada o usuário deve clicar no botão  `Linha Cotadora`  diretamente na barra de ferramentas pelo menu `DSGTools` > `Ferramentas de Produção` > `Linha Cotadora`. Também é possível acessar a ferramenta pelo ícone apresentado na figura abaixo.

![acessando a ferramenta `Linha Cotadora`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao45.png)

Ao se clicar no botão da ferramenta, uma nova janela aparecerá na parte inferior da área de desenho do QGIS. Nesta janela o usuário deverá definir qual a camada de curva de nível, qual o campo que deverá ser atualizado, definir o espaçamento das cotas e se o modo de atributação será em valores crescentes ou decrescentes.

![menu da ferramenta `Linha Cotadora`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao46.png)

Abaixo, pode-se ver um exemplo de ajustes para camadas de curvas de nível criadas em bancos EDGV 2.1.3.

![parâmetros utilizados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao47.png)

Ao se clicar no botão, a ferramenta de linha cotadora estará ativa. Ela funciona de maneira similiar a ferramentas de medição de distâncias. O usuário deve clicar na tela e criar uma linha. A linha é encerrada com o botão direito do mouse. Deve-se ter em consideração que a primeira curva de nível utilizada já deve ter a sua cota definida pelo usuário. Isso ocorre pois a primeira linha é usada como referência para a atualização das outras curvas de nível.

![`Linha Cotadora` sendo aplicada.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao48.png)

A partir da cota da primeira linha cruzada pela `Linha Cotadora`, as que são cruzadas têm sua cota atualizada somando ou subtraindo (dependendo do modo: crescente ou decrescente) o espaçamento fornecido à cota da última linha cruzada pela `Linha Cotadora`.

Havendo-se sucesso a seguinte mensagem aparecerá na tela.

![cotas atualizadas com êxito.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao49.png)

## Visualizador de Codelist e Valores

Ferramenta que permite acessar o dicionário de domínios dos atributos das classes, isto é, que contém a "tradução" dos valores associados aos atributos das classes. 

Para tanto, o usuário deve escolher a camada e o atributo a ser traduzido por meio das caixas disponíveis.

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

## Seletor Genérico

O `Seletor Genérico` que permite a seleção de feições de camadas visíveis sem a restrição de estar selecionada no QGIS. A ferramenta é acessada por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/generic_selection_button.png).

Funcionalidades:

- selecionar uma ou mais feições, independente de classes; e
- abrir o formulário de atributos de feições.

Comportamento da ferramenta:

- botão esquerdo do mouse: limpa seleção anterior, seleciona feição, e torna ativa a camada da feição selecionada;
- ```Control``` + botão esquerdo do mouse: adiciona feição às feições já selecioanadas;
- botão direito do mouse: abre o formulário de atributos da feição;
- ```Control``` + botão direito do mouse: limpa seleção; e
- ```Shift``` + clicar, arrastar e soltar o botão direito do mouse: desenha um retângulo, cujas feições interiores a este serão selecionadas.

O comportamento de seleção e abertura de formulários segue a prioridade Ponto > Linha > Polígono, salvo o caso em que já existe a seleção de uma feição de menor prioridade. Quando há a sobreposição de feições, um Menu é aberto especificando a feição em que atuará o respectivo comando e iluminando a feição quando sua linha está sobreposta pelo cursor do mouse.

![menu de contexto aberto para a seleção de feições.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/generic_selection1.png)

## Ferramenta de Inversão de Linhas

Permite a inversão do sentido de linhas selecionadas. A ferramenta pode ser utilizada por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/flip_line_tool_button.png).

![linha antes da inversão.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/flip_line1.png)

![linha após a inversão.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/flip_line2.png)

## Ferramenta de Aquisição com Ângulos Retos

Com esta ferramenta, pode-se adquirir vértices consecutivos de polígonos que formam segmentos de ângulos retos entre si. Para tanto, o usuário deve estar com a camada onde se deseja criar a feição ativa e o modo de edição iniciado.

![aquisição de feição com ângulo reto.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao57.png)

Caso haja segmentos não retos na mesma feição, basta segurar a tecla ```CTRL``` que, enquanto estiver pressionada, ignorará o comportamento da ferramenta.

![ângulo não reto em uma feição sendo adquirido com a ferramenta `DSGTools: Ferramenta de aquisição com ângulos retos`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao58.png)

Por fim, finaliza-se a criação de uma feição de forma usual, clicando-se com o botão direito.

![feição adquirida.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao59.png)

## Ferramenta de Aquisição à Mão Livre

Ferramenta que permite a aquisição de feições acompanhando o movimento do _mouse_ sem a necessidade de cliques. Funciona para camadas de primitivas polígono ou linha. Iniciado pelo botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_acquisition_button.png). Para finalizar a criação da feição basta clicar com o botão direito.

IMPORTANTE: para a utilização da ferramenta é necessário que a camada ativa seja do tipo polígono ou linha e que esteja em modo de edição.

![aquisição de feição com a ferramenta `DSGTools: Ferramenta de Aquisição à Mão Livre`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_acquisition1.png)

## Ferramenta de Reshape à Mão Livre

Tal qual a `Ferramenta de Aquisição à Mão Livre`, `Ferramenta de Reshape à Mão Livre` se baseia no movimento do mouse, porém com o objetivo de **alterar** a geometria das feições que cruza.

Ativada por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_reshape_button.png), ele possui dois comportamentos:

>1. quando não existe feição selecionada na camada ativa e em edição, TODAS as feições cruzadas serão modificadas; e
>2. quando existe ao menos uma feição selecionada na camada ativa e em modo de edição, SOMENTE feições selecionadas serão alteradas (ex. caso a geometria desenhada cruze feições não selecionadas da camada em trabalho, estas NÃO serão modificadas).

IMPORTANTE: para a utilização da ferramenta é necessário que a camada ativa seja do tipo polígono ou linha e que esteja em modo de edição.

![antes (a) e depois (b) do uso da `DSGTools: Ferramenta de Reshape à Mão Livre`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_reshape1.png)

## Alterar Visibilidade de Todos os Textos

Por meio da `Alterar Visibilidade de Todos os Textos`, pode-se, rapidamente, alternar a visibilidade de _labels_ das camadas do canvas.

Dispõe-se de 5 modos:

1. alternar a visibilidade para TODAS as camadas registradas no canvas (por meio do ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/toggleAllLabels.png));
2. alternar a visibilidade para o conjunto de camadas selecionadas no canvas (por meio do ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/toggleSelectedLayersLabel.png)); e
3. alternar a visibilidade para SOMENTE a camadas ativa no canvas (por meio do ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/toggleActiveLayerLabel.png)).
4. alterna a visibilidade da camada ativa, (por meio do ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/toggleActiveLayerVisib.png)); e
5. alterna a visibilidade dos vértices da camada ativa (por meio do ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/toggleActiveLayerVertex.png)).

## Ferramenta de Área Mínima

Esta é uma ferramenta voltada para a aquisição vetorial de acordo com a ET-ADGV. Ela permite que o operador defina a escala do produto e defina a área mínima a ser adquirida. Também é possível escolher a forma geométrica que auxiliará o operador (círculo ou quadrado). A ferramenta pode ser acessada pelo seguinte botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_area_minima.png)

Ao clicar no botão será possível ver o seguintes botões:

![ferramenta `DSGTools: Ferramenta de Área Mínima`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao51.png)

Ao se definir os parâmetros e clicando-se em ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_area_minima2.png) é possível ver a forma selecionada sendo desenhada sobre a área de desenho do QGIS. Qualquer feição completamente dentro da forma deve ser adquirida como ponto, caso contrário, deve ser adquirida como área.

Na figura a seguir, vemos um exemplo de uso ao se medir se a construção em questão deve ser adquirida como área ou ponto.

![verificação de construção no terreno.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao52.png)

É possível adicionar mais opções de tamanho clicando no ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/area_minima_add.png). Em seguida definindo tamanho desejado e texto para a caixa de seleçao.

Para retirar a ferramenta basta clicar com botão direito.

## Desenhar forma

É o botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_area_minima2.png) da ferramenta `DSGTools: Ferramenta de Área Mínima`.

## Ferramenta de inspeção de feições

Esta ferramente é útil para o operador responsável pela revisão. Ela permite que cada feição de uma camada seja inspecionada em sequência. Seu uso é iniciado pelo clique no botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes.png) presente na barra de ferramentas do DsgTools.

Ao clicar no botão será possível ver o seguintes botões: 

![ferramenta `DSGTools: Ferramenta de inspeção de feições`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/producao50.png)

Devem ser escolhidas a camada que será inspecionada, nível de zoom / escala de visualização e na última caixa, opcional, a criação de filtro por expressão do QGIS. Para inspecionar a camada atual basta clicar no ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_inspecionar_atual.png)

Ao se definir os parâmetros e clicando-se em ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes2.png) ou ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes3.png) é possível iterar sobre as feições. Também é possível definir o ID da feição manualmente.

## Inspecionar anterior

É o botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes2.png) da ferramenta `DSGTools: Ferramenta de inspeção de feições`.

## Inspecionar próximo

É o botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes3.png) da ferramenta `DSGTools: Ferramenta de inspeção de feições`.

## Ferramenta de Informações de Raster

Ferramenta criada com o intuito de facilitar etapas da produção cartográfica de dados geoespaciais vetoriais com o suporte de insumos do tipo raster. Ela é composta por 3 funcionalidades: `Tooltip de Bandas`, `Visualização Dinâmica de Histograma` e o `Definir Valor de Ponto`. Ativável pelo botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/raster_information_tool.png).

## _Tooltip_ de Bandas

Ferramenta que exibe o valor de banda como *tooltip* de acordo com a posição do *mouse* em *canvas*. No caso de *rasters* com mais de uma banda, apenas o valor da primeira banda é exposto. Ativável por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/band_tooltip_button.png).

![informação de banda sendo mostrada na posição do mouse.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/band_tooltip1.png)

## Visualização Dinâmica de Histograma

Ferramenta que altera a visualização do raster selecionado ajustando-o de forma dinâmica com base no histograma dos pixels em tela. Ativo enquanto o botão estiver ativo. Habilitado por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/dynamic_histogram_view_button.png).

![antes de ativar a ferramenta.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/dynamic_histogram_view1.png)

![após de ativar a ferramenta.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/dynamic_histogram_view2.png)

## Definir Valor de Ponto

Adquire feições de primitiva do tipo ponto populando um de seus atributos com o valor de *pixel* do *raster* equivalente à sua posição. Há a possibilidade de definir a precisão do valor a ser capturado de acordo com as configurações em `Options`, menu de configuração de parâmetros do **_DSGTools_**.

![configuração da ferramenta `DSGTools: Definir Valor de Ponto`.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/set_point_value_from_raster_options.png)

Para utilizar a ferramenta `Definir Valor de Ponto` deve-se:

1. selecionar e ativar a edição da camada a qual deseja-se adicionar a feição;
2. ativar a ferramenta por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/set_point_value_from_raster_button.png);
3. clicar no *canvas* para adquirir o ponto; e
4. escolher o campo/atributo alvo da captura de informação de banda.

![escolha do campo "cota" a ser preenchido.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/set_point_value_from_raster1.png)

A ferramenta pode ser utilizada tanto para adquirir um ponto (por meio de um clique em tela), ou (re)atributa um conjunto de pontos. Para (re)atributar basta segurar a tecla Shift e, segurando o clique esquerdo do mouse, arrastar o mouse, cobrindo com o retângulo gerado as feições que se deseja modificar.
