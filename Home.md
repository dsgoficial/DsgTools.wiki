[Manual do DSGTools em PDF (v3.0.8)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.0.8.pdf)

[Manual do DSGTools em PDF (v3.1)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.1.pdf)

[Manual do DSGTools em PDF (v3.2)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/manuais/Manual_DsgTools_3.2.pdf)

[Versão em PDF do manual da versão em desenvolvimento (v4.0dev)](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/scripts_conversao_pdf/Manual_DSG_Tools.pdf)

[API do DSGTools (para desenvolvedores)](https://dsgoficial.github.io/DSGTools-api/doc/index.html)

## Alterações da versão 4.0

O lançamento da nova versão LTR do QGIS ([QGIS Madeira '3.4'](https://www.qgis.org/pt_BR/site/forusers/download.html)) vem acompanhada de diversas [alterações de API](https://qgis.org/api/api_break.html) e tecnologias utilizadas (como PyQt5 e Python3).

Estas alterações instigaram o DSGTools realizar, também, uma grande modificação em sua API, com refatorações de código, resenho de interfaces e, claro, correções de _bugs_ e melhorias de _performance_ e UX. A seguir, é apresentado as principais alterações do DSGTools.

## [Ferramentas de Servidor](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Servidor)

A ferramenta de configuração de servidores, agora, conta com um campo ```Padrão```, que define qual a conexão PostgreSQL globalmente para o DSGTools, de modo que ferramentas tenham acesso agilizado aos bancos de dados da conexão escolhida.

![janela da ferramenta de configuração de servidores.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/create_db.png)

## Ferramentas de Bancos de Dados

1. **Criação de bancos de dados**

A criação de bancos PostgreSQL e SpatiaLite, agora dividem uma mesma interface, definindo-se qual o formato de banco a ser criado por meio de uma guia na sua janela.

![janela da ferramenta de criação de bancos.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/gifs/changelog/create_db.png)

2. **Conversão de bancos de dados**

O conversor de dados foi completamente redesenhado. A interface foi refeita a fim de comportar uma nova proposta de conversão, que permite ao usuário a conversão M -> N (de mais de um banco para mais de uma fonte), sendo possível a conversão entre Geopackages, SpatiaLite, PostgreSQL e Shapefiles (?), sem restrições de qual o formato dos bancos de entrada ou dos de saída.

Mais informações em: [seção de conversão de dados do manual](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Banco-de-Dados#converter-banco-de-dados).

## Ferramentas de Camadas

Foi adicionado o suporte ao carregamento de bancos Geopackage por meio do ```Layer Loader```.

## Ferramentas de Produção

As ferramentas de produção tiveram mudanças pontuais, desde a apresentação das ferramentas no QGIS, conforme imagem abaixo, ao código _core_ de algumas de suas funcionalidades.

[divisórias entre _toolboxes_, _map tools_ e _toolbars_.]()

1. Caixa de Ferramentas de Validação

(Ainda não está disponível)

A interface está sendo reprojetada de modo a propiciar ao usuário um ambiente de validação em que sejam bem definidos os fluxos de trabalho a serem executados, mantendo-se, assim, o passo com a gestão de projeto.

Além disso, os algoritmos de validação do DSGTools foram todos migrados para implementação em Python, adptou-se à caixa de algoritmos do Processing, criando o provedor de algoritmos do DSGTools. Esta alteração, além de permitir a integração com outros algoritmos disponibilizados no QGIS, permitiu a inclusão de rotinas do FME no fluxo de trabalho de validação pelo QGIS. Mais sobre os algoritmos do DSGTools na [seção de algoritmos de validação]().

2. A ```Ferramenta de (Re)Classificação de Feições``` foi renomeada para ```Ferramenta de Classificação de Feição```

3. Ferramenta de Círculo foi removida do plugin, uma vez que há a disponibilização de uma, nativa do QGIS, que cumpre o que a ferramenta se propunha a realizar.

4. Adicionada a [```DSGTools: Ferramenta de Reshape à Mão Livre```](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#dsgtools-ferramenta-de-reshape-%C3%A0-m%C3%A3o-livre), que ofere a opção de _reshape_ tal qual a ```DSGTools: Ferramenta de Aquisição à Mão Livre```.

![exemplo de _reshape_](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/6-ferramenta_de_producao/free_hand_reshape1.png)

5. Adicionada a [```DSGTools: Toggle Labels Visibility```](https://github.com/dsgoficial/DsgTools/wiki/Ferramentas-de-Produ%C3%A7%C3%A3o#dsgtools-toggle-labels-visibility), que permite alternar de maneira eficiente a visibilidade de _labels_.

## BDGEx

Foi atualizado o catálogo de serviços disponibilizados pelo [Banco de Dados Geográficos do Exército](https://bdgex.eb.mil.br/mediador/).
