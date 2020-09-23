[Manual do DSGTools em PDF (v3.0.8)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.0.8.pdf)

[Manual do DSGTools em PDF (v3.1)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.1.pdf)

[Manual do DSGTools em PDF (v3.2)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.2.pdf)

[Versão em PDF do manual da versão em desenvolvimento (v4.0dev)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/scripts_conversao_pdf/Manual_DSG_Tools.pdf)

[API do DSGTools (para desenvolvedores)](https://dsgoficial.github.io/DSGTools-api/doc/index.html)

## Alterações da versão 4.0

O lançamento da nova versão LTR do QGIS ([QGIS Madeira '3.4'](https://www.qgis.org/pt_BR/site/forusers/download.html)) vem acompanhada de diversas [alterações de API](https://qgis.org/api/api_break.html) e tecnologias utilizadas (como PyQt5 e Python3).

Estas alterações instigaram o DSGTools a realizar, também, uma grande modificação em sua API, com refatorações de código, redesenho de interfaces, e claro, correções de _bugs_ e melhorias de _performance_ e UX. A seguir, é apresentado as principais alterações do DSGTools.

Dentre as principais mudanças, destaca-se o novo paradigma de funcionamento da caixa de validação, que teve seus processos migrados para o Processing, estrutura nativa do QGIS, além da extensão de suporte a bancos Geopackage de modelagem EDGV em diversas ferramentas do DSGTools.

## [Ferramentas de Servidor](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Servidor)

A ferramenta de configuração de servidores (PostgreSQL), agora, conta com um campo ```Padrão```, que define qual a conexão PostgreSQL globalmente para o DSGTools, de modo que ferramentas tenham acesso agilizado aos bancos de dados da conexão escolhida.

![janela da ferramenta de configuração de servidores.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/create_db.png)

## [Ferramentas de Bancos de Dados](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Banco-de-Dados)

1. **Criação de bancos de dados**

A ferramenta de criação de bancos de dados, agora dividem uma mesma interface, definindo-se qual o formato de banco a ser criado por meio de uma guia na sua janela.

A criação de bancos de modelagem EDGV pelo DSGTools não mais oferece suporte à modelagem F Ter 2ª Ed (Força Terrestre 2ª Edição) e passa a oferecer bancos no formato Geopackage para as modelagens suportadas, além das já suportadas anteriormente PostgreSQL e SpatiaLite.

![janela da ferramenta de criação de bancos.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/create_db.png)

2. **Conversão de bancos de dados**

O conversor de dados foi completamente redesenhado. A interface foi refeita a fim de comportar uma nova proposta de conversão, que permite ao usuário a conversão M -> N (de mais de uma fonte de dados para mais de um destino), sendo possível a conversão entre Geopackages, SpatiaLite e PostgreSQL, e também a conversão direta entre formatos distintos.

Mais informações em: [seção de conversão de dados do manual](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Banco-de-Dados#converter-banco-de-dados).

## [Ferramentas de Camadas](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Camadas)

Foi adicionado o suporte ao carregamento de bancos de dados Geopackage por meio do ```Layer Loader```.

## [Provedor de Algoritmos](https://github.com/dsgoficial/DsgTools/wiki/DSGTools-Provedor-de-Algoritmos)

Os processos de validação do DSGTools são disponibilizados por meio da estrutra da ferramenta `_Processing_`, do próprio QGIS. Permitindo a criação de modelos pelo `Modelador em processamento` da `Caixa de Ferramentas de processamento` nativos do QGIS, de modo a criar encadeamentos entre os próprios algoritmos do DSGTools, além de todos os outros disponibilizados pelo QGIS. 

## [Ferramentas de Produção](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o)

As ferramentas de produção tiveram mudanças pontuais, desde a apresentação das ferramentas no QGIS, conforme imagem abaixo, ao código _core_ de algumas de suas funcionalidades.

[divisórias entre _toolboxes_, _map tools_ e _toolbars_.]()

1. Caixa de Ferramentas de Validação

A interface foi reprojetada de modo a propiciar ao usuário um ambiente de validação em que sejam bem definidos os fluxos de trabalho a serem executados, mantendo-se, assim, o passo com a nova perspectiva de gestão de projetos cartográficos proposto dentro da DSG.

Além disso, os algoritmos de validação do DSGTools foram todos migrados para implementação exclusivamente em Python, adaptando-os à caixa de algoritmos do Processing, criando o provedor de algoritmos do DSGTools. Esta alteração, além de permitir a integração com outros algoritmos disponibilizados no QGIS, permitiu a inclusão de rotinas do FME no fluxo de trabalho de validação pelo QGIS. Mais sobre os algoritmos do DSGTools na [seção de algoritmos de validação]().

A unidade básica de trabalho da Caixa de Validação passou a ser o `Fluxo de Trabalho`. O fluxo de trabalho é uma materialização da sequência de passos a serem realizados em etapas de validação/asserção de qualidade de dados geoespaciais. Nele são definidos como "passos" os **modelos** criados pelo usuário por meio do [Modeler](https://docs.qgis.org/2.8/pt_BR/docs/user_manual/processing/modeler.html), que, por sua vez, incluem um ou mais algoritmos disponibilizados no Processing.

Destaca-se que o `Fluxo de Trabalho` pode ser exportado e importado, tornando seu compartilhamento algo trivial, com preservação de seus metadados e algoritmos encapsulados. Destaca-se que há a necessidade de o algoritmo estar disponível na máquina anteriormente à importação do `Fluxo de Trabalho`.

O `Fluxo de Trabalho` exige que os modelos cadastrados tenham já registrados todas as camadas de entrada nominalmente, sendo as camadas de saída populadas automaticamente e direcionadas a camadas temporárias. Sobre as camadas de saída, considerando-se que, em geral, são camadas de _flags_, foram definidos os seguintes comportamentos:

- possibilidade de se carregar as camadas de saída ao final da execução do modelo;
- possibilidade de aviso de que um determinado modelo tenha levantado _flags_;
- possibilidade de interrupção do `Fluxo de Trabalho` imediatamente após a conclusão de um modelo, caso este tenha levantado _flags_;
- possibilidade de interrupção manual do `Fluxo de Trabalho`;
- possibilidade de continuidade do `Fluxo de Trabalho` a partir do primeiro algoritmo que não tenha sido concluído (ou que não tenha interrompido o `Fluxo de Trabalho`);
- todos os modelos são executados de maneira sequencial, de acordo com a ordem definida na criação do `Fluxo de Trabalho` e jamais havendo concorrência de modelos;
- os modelos são executados em _threads_ secundárias, de modo que o trabalho no QGIS não precise ser interrompido durante a execução do `Fluxo de Trabalho` (deve-se evitar, porém, alterar os dados que possam ser utilizados pelo fluxos durante sua execução); e
- os `Fluxo de Trabalho` definidos em projeto são salvos em uma variável de projeto do QGIS (há a conservação de estado dos fluxos importados).

![exemplo de validação.]()

2. A ```Ferramenta de (Re)Classificação de Feições``` foi renomeada para ```Ferramenta de Classificação de Feições```

3. Ferramenta de Círculo foi removida do plugin, uma vez que foi disponibilizada uma ferramenta nativa do QGIS, que cumpre o que a a mesma se propunha a realizar.

4. Adicionada a [```DSGTools: Ferramenta de Reshape à Mão Livre```](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#dsgtools-ferramenta-de-reshape-%C3%A0-m%C3%A3o-livre), que oferece a opção de _reshape_ tal qual a ```DSGTools: Ferramenta de Aquisição à Mão Livre```.

![exemplo de _reshape_.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_reshape1.png)

5. Adicionada a [```DSGTools: Toggle Labels Visibility```](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#dsgtools-toggle-labels-visibility), que permite alternar de maneira eficiente a visibilidade de _labels_.

![exemplo de uso da ferramenta de gestão de visibilidade de rótulos.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_reshape1.png)

6. Adicionada a [```DSGTools: Quality Assurance Toolbar```](), que permite a execução de modelos do Processing de maneira facilitada.

Atualmente, os modelos executados não estão em _threads_ secundárias de modo que o usuário deve esperar a execução do modelo para resumir suas atividades. Além disso, tal qual os modelos da Caixa de Validação, a ferramenta assume que todas as variáveis que porventura não tenham sido pré-definidas serão camadas de saída e, automaticamente, serão direcionadas a camadas temporárias.

![exemplo de execução de modelo com a ```DSGTools: Quality Assurance Toolbar```.]()

## [BDGEx](https://github.com/dsgoficial/DsgTools/wiki/BDGEx)

Foi atualizado o catálogo de serviços disponibilizados pelo [Banco de Dados Geográficos do Exército](https://bdgex.eb.mil.br/mediador/).

## [Opções do DSGTools](https://github.com/dsgoficial/DsgTools/wiki/Op%C3%A7%C3%B5es)

Foi adicionada uma parte de parâmetros que controlam o funcionamento da ```DSGTools: Quality Assurance Toolbar```, sendo eles:

- o diretório dos quais os modelos são lidos (por padrão, utiliza-se o diretório padrão do QGIS);
- o carregamento de camadas de saída do modelo executado ao _canvas_;
- necessidade de confirmação do usuário antes da execução de modelos; e
- se o usuário deseja que os modelos adicionados ao diretório de execução sejam removidos ao final da sessão.
