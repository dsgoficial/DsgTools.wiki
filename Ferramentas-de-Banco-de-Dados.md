Para se iniciar a aquisicação de dados com o uso do padrão da EDGV é necessário um banco de dados. O plugin permite que sejam criados bancos de dados seguindo esta norma em PostGIS e em Spatialite, além de permitir gerenciamento de usuários dos bancos PostGIS criados.

![ferramentas de banco de dados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/1-ferramentas_de_bd.png)

## Criar banco de dados

### Criar PostGIS

_Observação: Caso se deseje acessar um banco de dados já criado em vez de criar um novo através do DSGTools, é possível utilizar a ferramenta Adicionar camada PostGIS. As listas de domínio, no entanto, não serão traduzidas adequadamente. Para tanto, basta configurar o servidor e carregar as camadas/categorias através do plugin no menu `Ferramentas de Camadas` ._

A criação de bancos de dados em PostGIS é feita a partir da seleção de:

- escolha de um servidor previamente cadastrado ( `Servidor:` ) ou crie um clicando em `Configurar Servidor` ;
- definição de um nome para o banco de dados ( `Banco de Dados:` );
- escolha de um sistema de referência espacial ( `SRS:` ); e
- seleção da versão da ET-EDGV ( `Versão da EDGV:` ) que será usada para a criação do banco de dados.

![criação de um banco PostGIS.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/3-ferramentas_de_bd.png)

### Criar SpatiaLite

A criação de bancos de dados em SpatiaLite é feita a partir da seleção de:

- uma pasta de destino para o arquivo SQLite ( `Selecionar Pasta` );
- um sistema de referência espacial ( `Sistema de Coordenadas` );
- definição de um nome do arquivo SQLite( `Nome do Arquivo` ); e
- seleção da versão da versão da ET-EDGV ( `Versão EDGV` ) que será usada para a criação do banco de dados.

![criação de um banco SpatiaLite.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/2-ferramentas_de_bd.png)

## Criação de Banco de Dados em Lote

Visando os grandes produtores de geoinformação o DSGTools permite a criação de bancos de dados em lote, como se pode ver na figura abaixo, facilitando a criação de bancos para grandes projetos.

![criação de um lote de bancos de dados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/4-ferramentas_de_bd.png)

Existem duas opções para criação de bancos em lote, elas são abordadas nos itens a seguir.

### Criar bancos de dados a partir de uma lista em um arquivo _.csv_

A criação de bancos com esta opção é feita com a seleção de um arquivo __.csv__ com os nomes dos bancos que serão criados, seleção de um sistema de referência espacial, seleção da versão da EDGV e com as definições de sufixo e prefixo. A figura abaixo mostra o estado inicial do diálogo.

![criação de bancos em lote a partir de arquivo .CSV.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/5-ferramentas_de_bd.png)

O arquivo __.csv__ com os nomes dos bancos deve possuir um nome de banco por linha.

A figura abaixo mostra um exemplo de seleção de parâmetros para criação de bancos. Vale lembrar que caso os nomes dos bancos sejam MI (como no exemplo abaixo) as molduras serão automaticamente criadas para agilizar o processo de criação de áreas de trabalho.

![exemplo de parâmetros para a criação de bancos em lote a partir de arquivo ___.csv___.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/6-ferramentas_de_bd.png)

### Criar bancos de dados baseados em um padrão autoincrementado

A criação de bancos com esta opção é feita com a seleção do número de bancos que se deseja criar, seleção de um sistema de referência espacial, seleção da versão da EDGV e com as definições de sufixo, nome base e prefixo. A incrementação dos bancos será feita inserindo, no nome do banco de dados, o número do banco que está sendo criado. A figura abaixo mostra o estado inicial da caixa de diálogo.

![criação de bancos em lote a partir de padrão autoincrementado.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/7-ferramentas_de_bd.png)

A figura abaixo mostra um exemplo de seleção de parâmetros para a criação dos bancos de dados.

![exemplo de parâmetros para a criação de bancos em lote a partir de padrão autoincrementado.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/8-ferramentas_de_bd.png)

Como resultado do exemplo da figura será criado os seguintes bancos de dados:
	    
                    projeto_ram1_2016

                    projeto_ram2_2016
	    
                    projeto_ram3_2016

## Converter banco de dados

A ferramenta de conversão de banco de dados foi reestruturada para o QGIS 3.0. Esta ferramenta permite a filtragem de quais camadas devem ser convertidas, assim como um filtro por meio de expressão pode ser aplicado além das opções de filtro espacial: _buffer_ e _clip_.

Além disso, a conversão oferece mais opções de conversão: saídas em Geopackage e a incorporação de da criação de bancos PostGIS e SpatiaLite. O processo é rodado em _task_ secundária, o que implica na possibilidade do usuário continuar o trabalho, __desde que não altere as fontes de dados a serem trabalhadas pelo módulo de conversão__.

_Driver_ atualmente suportados:

Leitura | Escrita
--------------------|--------------------
Shapefile, Geopackage, PostGIS, SpatiaLite | Shapefile, Geopackage, **PostGIS**, **SpatiaLite**

Na tabela acima, os *drivers* em negrito permitem a criação de bancos como *output*.

Por enquanto há apenas o suporte para a conversão entre modelos EDGV de mesma versão (conversão simples).
