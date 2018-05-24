Welcome to the DsgTools wiki!

[Versão em PDF do manual (v3.0.8)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.0.8.pdf)

[Versão em PDF do manual (v3.1.0) - em desenvolvimento](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.1.0.pdf)

[Versão em PDF do manual (v3.1.0_dev)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/scripts_conversao_pdf/Manual_DSG_Tools.pdf)

[API do DsgTools (para desenvolvedores)](https://dsgoficial.github.io/DSGTools-api/doc/index.html)

## Alterações PREVISTAS para a versão 3.2

Visando a constante evolução e otimização das linhas de produção cartográfica, o DSGTools terá novas funcionalidades, melhorias de uso e performance de ferramentas além de correção de _bugs_.

As seguintes ferramentas estão planejadas para disponibilização a partir da versão 3.2 do DSGTools. Algumas delas já estão disponíveis por meio do _branch_ de desenvolvimento: 3.2_dev.

### Novas funcionalidades

1. **Raster Info Tool**

Ferramentas que interage com layers Raster carregadas em canvas.

1.1 **DSGTools: Band tool**

Ferramenta que, quando ativada, expõe o(s) valor(es) de banda(s) do raster escolhido. Para ativá-la, basta acessá-la na barra de ferramentas por meio da `Raster Info Tool`, clicando no ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/changelog_preview/band_tooltip_button.png).

![Band tool](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog_preview/band_tool.gif)

1.2 **DSGTools: Dynamic histogram view**

Ferramenta que, quando ativada, ajusta o histograma de acordo com os pixels presentes no presente quadro de visualização. Para ativá-la, basta acessá-la na barra de tarefas por meio da `Raster Info Tool`, clicando no ícone ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/changelog_preview/dynamic_histogram_view_button.png).

![Dynamic histogram view](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog_preview/dynamic_histogram_view.gif)

1.3 **DSGTools: Set Point Value From Raster**

Ferramenta que atributa um campo de feição de primitiva do tipo ponto com o valor do pixel correspondente à sua posição de um raster. A ferramenta pode ser utilizada tanto para adquirir um ponto - por meio de um clique em tela -, ou (re)atributa um conjunto de pontos que for selecionados dentro de uma _bounding box_ criada ao arrastar o mouse e segurando o clique esquerdo do mouse ao se segura a tecla _SHIFT_. A ferramenta é acionada por meio do botão  ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/changelog_preview/set_point_value_from_raster_button.png).

![Dynamic histogram view](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog_preview/set_point_value_from_raster.gif)

2. **DSGTools: Flip Line Tool**

Ferramenta utilizada para a inversão do sentido de aquisição linhas. Esta ferramenta age sobre as linhas selecionadas, sendo ativada por meio do botão ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/changelog_preview/flip_line_tool_button.png).

![Flip Line Tool](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog_preview/flip_line_tool.gif)

3. **DSGTools: Free Hand Acquisistion**

A fim de facilitar a aquisição de novas feições, esta nova ferramenta, desenvolvida pelo contribuidor Jossan Costa ([@jossanCosta](https://github.com/jossanCosta)), adquire feições a partir do movimento do mouse, sem a necessidade de cliques. Para utilizá-la, basta, após iniciar o modo de edição da camada a ter a feição adquirida, clicar em ![](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/changelog_preview/free_hand_acquisition_button.png).

![Free Hand Acquisition](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog_preview/free_hand_acquisition.gif)

4. **DSGTools: Validation Toolbox**

Um novo processo foi adicionado à Caixa de Validação do DSGTools: `Hidrography Network Directioning`. O processo direciona uma rede de hidrografia, apontando erros de inconsistência de fluxo.

Parâmetros do método:

- `Select All Valid Lines`: indica se ao final do processo as linhas que foram consideradas válidas serão selecionadas;
- `Classify Nodes On Database`: indica se, caso já exista uma tabela de nós no banco, deverá ser feita a reclassificação dos nós em banco;
- `Select Reference Layer`: camada de referência do banco (normalmente é a moldura);
- `Search Radius`: distância considerada para a classificação dos nós quanto ao posicionamento espacial relativo às camadas de comparação (moldura e camadas de corpo d'água);
- `Network Layer`: camada da rede [de hidrografia] a ser direcionada;
- `Only Selected`: orientar somente as feições da rede selecionadas; e
- `Sink Layer`: camada que contém os _sumidouros_ e _vertedouros_ da rede.

Sobre o uso:
O ideal é que a classificação de nós (opção `Classify Nodes On Database`) da rede só seja executada duas vezes: na primeira e na última, após não haver mais erros apontados pelo processo. Isto porque um dos passos da validação é justamente o de coerência de fluxo com tipo de nó em banco (pode ser que o operador, inadvertidamente, altere uma linha conectada a um ponto de moldura, por exemplo). Lembrando que, a princípio, o método é recursivo e deve ser repetido após cada conserto dos trechos indicados como _flags_.

![Direcionamento de rede hidrográfica](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gif/changelog_preview/network_directioning.gif)

### Melhorias

1. **DSGTools: Ferramenta de Seleção Genérica**

+ **Rubberband destancando feições**: as feições que serão afetadas pela ação embaixo do cursor do mouse no menu de contexto são iluminadas por uma rubberband;
+ **Novo agrupamento do menu de contexto**: o menu de contexto se adapata às feições presentes na região de seleção aplicada, de acordo com o estado de seleção das feições e da quantidade de classes distintas;
+ **Seleção de classes de mesma primitiva**: quando há a contínua seleção de feições, as demais feições que poderão ser selecionadas dependem da primitiva mais forte (ponto > linha > polígono) do conjunto de feições já selecionadas (e.g. se houver uma classe do tipo "ponto", apenas pontos poderão ser selecionados complementarmente); e
+ **Otimização de performance**: ferramenta teve seu algoritmo de seleção otimizado, de forma a melhorar o tempo de execução.

![Ferramenta de seleção genérica](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gif/changelog_preview/network_directioning.gif)

2. **Validation Toolbox**

+ **Identificar Pontas Livres**: processo possui o parâmetro "Raio de busca" marcado como opcional;
+ **Filtro de flags dos processos de validação**: o filtro permite filtragem por processo **e** classe;
+ **Checar Regras Espaciais**: processo permite o não preenchimento da cardinalidade da regra (há casos em que a ocorrência da regra independe da cardinalidade); e
+ **Log de processos de validação**: o log exposto no QGIS foi alterado e faz parte do log apresentado no histórico e o histórico pode ser filtrado por usuário (que executou o processo).

3. **Options**

Agora alguns parâmetros das ferramentas `DSGTools: Ferramenta de Seleção Genérica` e `DSGTools: Free Hand Acquisistion` definidos acessando `Ferramentas DSG` > `Options`.

## Alterações da versão 3.1

*Acompanhando as melhorias no QGIS, o DSGTools agora possui versão mínima 2.18*

### Novas funcionalidades

1. **Novo modelo de banco de dados: EDGV 3.0**

A CONCAR (Comissão de Cartografia) disponibilizou em sua página de internet a versão preliminar da EDGV 3.0, a qual pode ser baixada nos seguintes links:

* [Versão preliminar do texto](http://www.concar.gov.br/detalheDocumentos.aspx?cod=365)

* [Versão preliminar dos anexos](http://www.concar.gov.br/detalheDocumentos.aspx?cod=366)

Foi implementada no DsgTools a norma supracitada. Por se tratar de uma norma preliminar, o banco implementado também é preliminar, ou seja, está sujeito a correções. A implementação é uma versão beta e a migração dos dados será a cargo do usuário. Após consolidação do modelo, a equipe do DSGTools disponibilizará um conversor da versão 2.1.3 para a versão 3.0.

2. **Novo processo de validação: Unir Linhas com Atributos Comuns**

Processo de validação que compara linhas que se conectam e as une baseado nos atributos, ou seja, linhas com mesmo conjunto de atributos serão unidas. Recebe como parâmetros a lista de camadas do tipo linha a serem unidas e parâmetros de atração (_snap_) utilizados na limpeza executada como pós processo. Neste processo existe a possibilidade de rodar somente nas feições selecionadas das camadas escolhidas. Após o procedimento de união, é executado um procedimento de limpeza no dado, para eliminar possíveis problemas advindos da união. A animação abaixo ilustra a execução do processo de unir linhas.

![Unir linhas](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/merge_lines.gif)

Para maiores informações sobre este método, visite [Unir linhas](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#unir-linhas-com-atributos-comuns) na nossa Wiki.

3. **Novo processo de validação: Identificar Pontas Soltas**

Processo de validação que serve para indicar problemas de conectividade. Recebe como parâmetros a camada a serem validada, o raio de busca, um parâmetro de escolha de somente os selecionados, a lista de filtros e o tipo de identificação.

![Identificar pontas soltas](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/identify_dangles.gif)

Para maiores informações sobre este método, visite [Identificar Pontas Soltas](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#identificar-pontas-soltas) na nossa Wiki.

4. **Novo processo de validação: Seccionar Linhas com Linhas**

Processo de validação que serve para aproximar linhas em um raio de atração e quebrar linhas nas intersecções.

![Quebrar linhas com linhas](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/line_on_line_overlay.gif)

Para maiores informações sobre este método, visite [Seccionar Linhas com Linhas](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#seccionar-linhas-com-linhas) na nossa Wiki.

5. **Novo processo de validação: Cortar Elementos Utilizando Áreas como Referência**

Processo que consiste cortar um conjunto de feições de acordo com as feições da camada de referência. Existem duas opções: manter os elementos fora da referência e descartar os elementos fora da referência.

![Cortar elementos utilizando áreas como referência](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/overlay_areas_with_elements.gif)

Para maiores informações sobre este método, visite [Cortar elementos utilizando áreas como referência](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#cortar-elementos-utilizando-%C3%81reas-como-refer%C3%AAncia) na nossa Wiki.

6. **Novo processo de validação: Identificar Buracos e Sobreposições em Camadas de Cobertura Terrestre**

Em uma camada de cobertura terrestre não pode haver nem buracos nem sobreposições. Devido a manipulação de dados durante a etapa de aquisição, podem ocorrer buracos e sobreposições de elementos sem que o operador perceba. Sendo assim, foi desenvolvido um processo de validação para verificar a ocorrência de buracos e sobreposições nas camadas que compõem a cobertura terrestre.

![Identificar buracos e sobreposições em camadas de cobertura terrestre](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/earth_coverage_gaps_and_overlaps.gif)

Para maiores informações sobre este método, visite [Identificar buracos e sobreposições em camadas de cobertura terrestre](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#identificar-buracos-e-sobreposi%C3%A7%C3%B5es-em-camadas-de-cobertura-terrestre) na nossa Wiki.

7. **Novo processo de validação: Identificar Buracos em Camadas**

Semelhante ao processo de identificar buracos na cobertura terrestre, porém identifica apenas buracos internos a camada.

Para maiores informações sobre este método, visite [Identificar Buracos em Camadas](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#identificar-buracos-na-camada) na nossa Wiki.

8. **Novo processo de validação: Identificar Sobreposições em Camadas**

Semelhante ao processo de identificar sobreposições na cobertura terrestre, porém identifica apenas sobreposições internas a camada.

Para maiores informações sobre este método, visite [Identificar Sobreposições em Camadas](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#identificar-sobreposi%C3%A7%C3%B5es-em-camadas) na nossa Wiki.

### Melhorias

1. **Ferramenta de seleção genérica agora abre um menu para que o usuário escolha a feição a ser selecionada quando há múltiplas opções para a seleção**

![Ferramenta de seleção genérica com menu de contexto](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/layer_selection.gif)

2. **Ferramenta de área mínima agora permite rotação do gabarito**

![Rotação da ferramenta de área mínima](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/rotate_shape.gif)

3. **Ferramenta de aquisição em ângulos retos agora permite aquisição de linhas**

![Aquisição de linhas usando a ferramenta de ângulos retos](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/right_angle_with_lines.gif)

4. **Ferramenta de aquisição de círculos agora permite aquisição de linhas**

![Aquisição de linhas usando a ferramenta de aquisição de círculos](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/circle_with_lines.gif)

5. **Nova interface para configuração dos Ajustes para a Ferramenta de (Re)Classificação**

![Nova interface para configuração dos ajustes para a ferramenta de (Re)Classificação](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/new_field_toolbox_config.gif)

A Ferramenta de (Re)Classificação agora permite:

* escolha de cores para os botões;

![Escolha de cores para os botões da ferramenta de (Re)Classificação](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/field_toolbox_button_color.gif)

* atribuição informações complementares (_tooltips_);

![Atribuição de informações complementares para os botões da ferramenta de (Re)Classificação](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/field_toolbox_tooltip.gif)

* escolher atributos a serem ignorados;
* escolher atributos como não editáveis; e
* atribuição de atalhos;

![Atribuição de atalhos para os botões da ferramenta de (Re)Classificação](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/field_toolbox_shortcut.gif)

* escolher na configuração quais formulários de feições deverão ser abertos;

6. **Melhorias na Caixa de Ferramentas de Validação:**

* Botão de rodar novamente o último processo de validação executado;

![Botão de rodar novamente o último processo de validação](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/re_run_process.gif)

* A caixa de ferramentas de validação agora mostra o tempo gasto na execução do processo de validação;
* Nova funcionalidade de limpar flags pelo tipo;

![Filtrar flags pelo tipo](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/clean_filtered_flags.gif)

* Nova funcionalidade de limpar todas as flags;

![Filtrar flags pelo tipo](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/clean_all_flags.gif)

* Nova funcionalidade de filtrar flags pelo tipo;

![Filtrar flags pelo tipo](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/filter_flags.gif)

* Novo histórico de validação;

![Novo histórico de validação](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/new_history.gif)

* Flags agora são carregadas após a execução de processos de validação;

7. **Possibilidade de associar ferramentas do DSGTools com atalhos:**

![Atalhos de ferramentas do DSGTools](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/shortcut.gif)


[**Pesquisa de qualidade do DSG Tools 3.1**](https://goo.gl/forms/wOxDMVSnsMPxK3aw1)

