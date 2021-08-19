Para se iniciar a aquisicação de dados com o uso do padrão da EDGV é necessário um banco de dados. O plugin permite que sejam criados bancos de dados seguindo esta norma em PostGIS e em Spatialite, além de permitir gerenciamento de usuários dos bancos PostGIS criados.

![ferramentas de banco de dados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/1-ferramentas_de_bd.png)

## Criar banco de dados

### Criar PostGIS, SpatiaLite ou Geopackage

_Observação: Caso se deseje acessar um banco de dados já criado em vez de criar um novo através do DSGTools, é possível utilizar a ferramenta Adicionar camada PostGIS. As listas de domínio, no entanto, não serão traduzidas adequadamente. Para tanto, basta configurar o servidor e carregar as camadas/categorias através do plugin no menu `Ferramentas de Camadas` ._

A criação de bancos de dados sob a modelagem EDGV é suportada pelo DSGTools para os formatos PostGIS, SpatiaLite e Geopackage. Para se definir, basta escolher a opção desejada e clicar na aba correspondente.

O processo de criação é análogo entre os formatos, havendo diferenças apenas na seleção da base de destino, uma vez que bancos PostGIS funcionam sob a forma de **serviço**, e SpatiaLite e Geopackage, **arquivos**.

Assim, como reflexo desta diferença fundamental, o parâmetro que de seleção do "local de armazenamento" da nova instância de banco é diferente: para PostGIS escolhe-se o servidor que irá receber o novo banco, enquanto nos demais, escolhe-se o diretório onde o arquivo do banco de saída será criado.

Os parâmetros de criação de bancos de dados EDGV são, portanto:

Parâmetro | Exclusivo para | Descrição
:----------:|:--------------:|:---------------------------------------:|
`Server` | PostGIS | Servidor que irá abrigar o novo banco PostGIS criado.
`Select Database` | SpatiaLite | Diretório para o arquivo gerado contendo o novo banco SpatiaLite.
`Select File` | Geopackage | Diretório para o arquivo gerado contendo o novo banco Geopackage.
`Select Projection` | Todos | Sistema de coordenadas de todas as camadas criadas.
`Create from EDGV template` | Todos | Modelagem da EDGV cuja estrutura será criada no novo banco.
`Create from database template` | Todos | Caso o usuário queira criar um banco cujo modelo não seja ofertado pelo DSGTools mas tenha uma "semenete", basta indicá-lo (deve ser PostGIS).
`Database Name` | Todos | Nome do banco a ser criado.

![criação de bancos pelo DSGTools.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/3-ferramentas_de_bd/create_db.png)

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

Além disso, a conversão oferece mais opções de conversão: saída em Geopackage e a incorporação da criação de bancos PostGIS, SpatiaLite e Geopackage ao processo de conversão.

_Drivers_ atualmente suportados:

Leitura | Escrita
--------------------|--------------------
Shapefile, Geopackage, PostGIS, SpatiaLite | **Geopackage**, **PostGIS**, **SpatiaLite**

Na tabela acima, os *drivers* em negrito permitem a __criação__ de bancos como *output*.

Por enquanto há apenas o suporte para a conversão entre modelos EDGV de mesma versão (conversão simples).
