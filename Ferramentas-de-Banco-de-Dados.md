Para se iniciar a aquisicação de dados com o uso do padrão da EDGV é necessário que se crie inicialmente um banco de dados.

O plugin permite que sejam criados bancos de dados em PostGIS e em Spatialite, além de permitir gerenciamento de usuários dos bancos PostGIS criados.

![bd1](https://github.com/jpesperidiao/PFC16/blob/master/imagens/1-catalogo_de_servidores.png)
```diff
- Observação: o nome do banco de dados, obrigatoriamente, deve ser em letras minúsculas.
```

### Criar Spatialite

A criação de bancos de dados em Spatialite é feita a partir da seleção de:

- uma pasta de destino para o arquivo SQLite ( Selecionar Pasta );
- um sistema de referência espacial ( Sistema de Coordenadas );
- definição de um nome do arquivo SQLite( Nome do Arquivo ); e
- seleção da versão da versão da ET-EDGV ( Versão EDGV ) que será usada para a criação do banco de dados.


![bd2](https://github.com/jpesperidiao/PFC16/blob/master/imagens/2-catalogo_de_servidores.png)

### Criar PostGIS

_Observação: Caso se deseje acessar um banco de dados já criado em vez de criar um novo através do DSG Tools, é possível utilizar a ferramenta Adicionar camada PostGIS. As listas de domínio, no entanto, não poderão ser acessadas normalmente. Para tanto, basta configurar o servidor e carregar as camadas/categorias através do plugin no menu 
"Ferramentas de Camadas"._

A criação de bancos de dados em PostGIS é feita a partir da seleção de:

- escolha de um servidor previamente cadastrado ( `Servidor:` ) ou crie um clicando em `Configurar Servidor` ;
- definição de um nome para o banco de dados ( `Banco de Dados:` );
- escolha de um sistema de referência espacial ( `SRS:` ); e
- seleção da versão da ET-EDGV ( `Versão da EDGV:` ) que será usada para a criação do banco de dados.


![bd3](https://github.com/jpesperidiao/PFC16/blob/master/imagens/3-catalogo_de_servidores.png)

## Criação de banco de dados

Visando os grandes produtores de geoinformação o DSGTools permite agora a criação de bancos de dados em lote, como se pode ver na figura abaixo, facilitando a criação de bancos para grandes projetos.

![bd4](https://github.com/jpesperidiao/PFC16/blob/master/imagens/4-catalogo_de_servidores.png)

Existem duas opções para criação de bancos em lote, elas são abordadas nos itens a seguir.

### Criar bancos de dados a partir de uma lista em um arquivo csv

A criação de bancos com esta opção é feita com a seleção de um arquivo csv com os nomes dos bancos que serão criados, seleção de um sistema de referência espacial, seleção da versão da EDGV e com as definições de sufixo e prefixo. A figura abaixo mostra o estado inicial do diálogo.

![bd5](https://github.com/jpesperidiao/PFC16/blob/master/imagens/5-catalogo_de_servidores.png)