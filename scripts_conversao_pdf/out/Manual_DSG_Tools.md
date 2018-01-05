
# Home
Welcome to the DsgTools wiki!

[Versão em PDF do manual (em desenvolvimento).](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/scripts_conversao_pdf/DsgTools.pdf)


\pagebreak[1]

# Introdução
O plugin DSG Tools foi desenvolvido pela Diretoria de Serviço Geográfico (DSG) para ser possível executar a fase de aquisição cartográfica com o uso do QGIS. Este manual está dividido em submenus de acordo com as funcionalidades do plugin. Tais funcionalidades são feitas de acordo com as [Normas Técnicas do Sistema Cartográfico Nacional para a INDE](http://www.geoportal.eb.mil.br/index.php/inde2) que pode ser encontrada na página do [Geoportal da DSG](http://www.geoportal.eb.mil.br/).

No vídeo abaixo mostramos o processo de instalação e a visão geral do plugin.

[![Visão Geral](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/youtube/nrR3AQWPWWs.jpg)](http://www.youtube.com/watch?v=nrR3AQWPWWs)

\pagebreak[1]

# Catálogo de Servidores
Abaixo podem ser acessadas as informações acerca das ferramentas de servidores existentes no DsgTools

![Cat. Servidores](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/1-catalogo_de_servidores.png)


## Configurar Servidor

Aqui é possível ver um vídeo mostrando como realizar a configuração de servidores. Para maiores detalhes conceituais existem, abaixo do vídeo, os conceitos relacionados.

[![Configurar Sevidor 1](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/youtube/7jUluKrOz44.jpg)](http://www.youtube.com/watch?v=7jUluKrOz44)

Para se iniciar o uso do plugin os servidores de banco de dados devem ser catalogados. Esse catálogo é feito no menu:

Ferramentas DSG – Catálogo de Servidores – Visualizar Servidor

A janela a seguir é onde são listados os servidores configurados. É possivel se adicionar uma nova conexão ( `Adicionar` ), remover ( `Remover` ), editar ( `Editar` ) e testar ( `Testar` )

![2 Cat. Serv.](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/2-catalogo_de_servidores.png)

A janela a seguir é aberta quando se clica em `Adicionar` ou `Editar` . Deve-se preencher um nome para a identificação do servidor (a critério do usuário), o endereço do servidor (endereço IP ou localhost em caso de servido local), a porta de acesso, além de usuário e senha de acesso.

![3 Cat. Serv.](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/3-catalogo_de_servidores.png)

Quando configurado, o servidor aparecerá na lista de servidores conforme a imagem a seguir. Após a configuração, é possível testar a conexão clicando-se em `Testar` .

![4 Cat. Serv.](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/4-catalogo_de_servidores.png)

## Gerenciar os Bancos de Dados de Servidor

Um administrador de bancos de dados pode desejar gerenciar bancos de dados criados ou não pelo DsgTools, clicando em `Ferramentas DSG` > `Catálogo de Servidores` > `Gerenciar bancos de dados de um servidor` . A figura 5 mostra o estado inicial da ferramenta.

![5 Cat. Serv.](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/5-catalogo_de_servidores.png)

O primeiro passo para iniciar o gerenciamento é selecionar um servidor. Após isso deve-se selecionar os bancos que serão gerenciados, múltiplos bancos podem ser selecionados (Para facilitar este manual, apenas um banco será usado).

Após selecionar um servidor deve ser selecionado uma versão de banco de dados. O DSTools permite trabalhar com bancos ET-EDGV 2.1.3, ET-EDGV Fter 2ª Edição e bancos não ET-EDGV. A partir da versão 3.0 o DSGTools permite acesso a qualquer banco PostGIS, tornando o DSGTools uma ferramenta genérica no que diz respeito a bancos PostGIS. A figura mostra o caso da seleção de bancos EDGV 2.1.3.

![Seleção de bancos EDGV 2.1.3](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/6-catalogo_de_servidores.png)

Os botões em destaque no meio do diálogo acima permitem respectivamente, gerenciar tudo, gerenciar somente os bancos selecionados, remover somente os selecionados da gestão, remover todos os bancos da gestão.

Após a seleção é possível acessar abas com funcionalidades específicas, cada uma delas será abordada nos itens a seguir.

### Administração do Banco de Dados

A figura 7 mostra o que se obtem ao se entrar nesta aba.

![Administração de banco de dados](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/7-catalogo_de_servidores.png)

Nela é possível:

- Apagar os bancos selecionados
- Atualizar versão do PostGIS: Esta ferramenta permite que bancos criados com versões antigas do PostGIS (menores que a versão atualmente instalada) sejam atualizados de maneira automática.
- Criar Visões com domínios resolvidos: Permite que sejam criadas visões das tabelas dos bancos selecionados com os domínios resolvidos, ou seja, ao invés de se ver os números dos code lists da EDGV é possível ver diretamente o texto dos domínios.

### Gerenciamento de estilos

A figura 8 mostra o que se obtem ao se clicar nesta aba.

![Gerenciamento de estilos](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/8-catalogo_de_servidores.png)

Nesta aba é possível Importar estilos para o banco selecionado e Deletar estilos do banco selecionado.

###  Permissões

O sistema de gerenciamento de permissões do DSGTools evoluiu na versão 3.0, ficando mais amigável ao usuário. Vejamos as diferenças implementadas. A figura 9 mostra a situação inicial da aba de permissões.

![Gerenciamento de permissões](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/9-catalogo_de_servidores.png)


Nos itens seguintes serão abordadas cada uma das ferramentas desta aba.

**Gerenciar usuários**

No botão gerenciar usuários é possível criar, remover e mudar senha de usuários no PostgreSQL. Ao se clicar no botão se obtém o diálogo mostrado na figura 10.

![Gerenciando usuários](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/10-catalogo_de_servidores.png)

Ao se clicar em Criar Usuário se obtém o seguinte:

![11 Cat. Serv.](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/11-catalogo_de_servidores.png)

A criação de usuários é direta e simples, basta entrar com os dados solicitados e clicar em `Criar Usuário` .
Ao se clicar em `Alterar Senha` se obtém o seguinte:

![Alterarando Senha de Usuários](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/12-catalogo_de_servidores.png)

Basta entrar com a senha nova e repetir a mesma para garantir que os dados foram entrados corretamente e clicar em Alterar Senha.

Finalizando, para se remover usuários basta selecionar pelo menos um e clicar em Remover Usuário.

**Gerenciar Perfis**

Ao se clicar em Gerenciar Perfis se obtém o seguinte:

![Editando permissões](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/13-catalogo_de_servidores.png)

Neste diálogo é possível criar e apagar modelos de permissões e salvar mudanças ou reverter tudo ao estado original. Para se criar um perfil deve-se clicar em Criar Perfil e posteriormente deve-se selecionar o banco que será usado como base para a criação do modelo de permissões. Preencha o campo Nome da Propriedade com o nome desejado para o modelo de permissões. No exemplo abaixo é mostrado a criação de um modelo de permissões para hidrografia.

![Modelo de permissão para hidrografia](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/14-catalogo_de_servidores.png)

Ao se confirmar a escolha é possível ver a seguinte figura onde é possível definir que partes do banco terão permissões de leitura e/ou escrita. No caso em questão se deseja que seja possível ler tudo e somente escrever na categoria hidrografia. A figura 14 mostra o resultado esperado.

![Permissões de leitura total e escrita em hidrografia](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/15-catalogo_de_servidores.png)

Após terminar de editar o modelo basta clicar em Salvar mudanças no perfil para terminar a edição. Agora a permissão está disponível para ser aplicada aos usuários do banco, isso pode ser visto na figura 15.

![Modelo de permissão disponível](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/16-catalogo_de_servidores.png)

Para seguir, resta aplicar o modelo de permissões criado a algum usuário, para tanto deve se clicar com o botão direito do mouse no modelo criado para ter acesso a opção `Gerenciar Permissões de Usuários` .

![Gerenciando permissões de usuário](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/17-catalogo_de_servidores.png)

Ao se clicar no menu mostrado se obtém o seguinte:

![Gerenciando permissões de usuário](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/18-catalogo_de_servidores.png)

Os botões centrais funcionam conforme já mencionado anteriormente. Basta selecionar os usuários aos quais se deseja atribuir o modelo de permissão selecionado e clicar em Aplicar Mudanças para concluir, como se pode ver na figura abaixo. Neste diálogo é possível atribuir e desatribuir usuários de maneira unificada.

![Atribuindo permissões](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/19-catalogo_de_servidores.png)

Agora é possível ver na figura 19 que o usuário user_a possui a permissão para ler todo o banco real1, porém só possui permissão para escrever nas classes da categoria de hidrografia.

![Permissão atribuida](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/20-catalogo_de_servidores.png)

Na janela da figura 17 é possível gerenciar permissões de usuários de maneira unificada, porém caso se deseje revogar permissões de um usuário específico é possível clicar com o botão direito nele e clicar Revogar usuário como se pode ver na figura abaixo.

![Revogando usuário específico](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/21-catalogo_de_servidores.png)

**Importação/Exportação**

Esta aba também permite que modelos de permissões sejam importados e exportados, essas opções são acessadas pelos botões presentes ao lado como se pode ver na figura abaixo.

![Botões de importação/exportação](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/22-catalogo_de_servidores.png)

### Cobertura Terrestre

Esta aba permite que sejam criados ajustes de cobertura terrestre que possibilitam a aquisição de feições por meio da abordagem de linha/centróide. A situação inicial desta aba pode ser vista na figura abaixo.

![Ajustes de cobertura terrestre](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/23-catalogo_de_servidores.png)

**Criar ajuste**

Os ajustes de cobertura terrestre dependem da seleção de um banco de dados que será utilizado como base conforme visto na figura 13. Supondo que o nome do ajuste em questão tenha sido definido como linha_centroide, se obtém o seguinte:

![Criando ajuste de cobertura terrestre](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/24-catalogo_de_servidores.png)

Vamos supor que se deseja iniciar um ajuste do zero, para tanto se deve clicar em Cancelar, isso mostrará a seguinte janela:

![Criando o ajuste](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/25-catalogo_de_servidores.png)

Agora se inicia o ajuste propriamente dito, para tanto deve se escolher a classe de moldura. Ao se escrever o nome as camadas possíveis são filtradas. Para bancos EDGV basta escrever moldura, selecionar a classe public.aux_moldura_a e clicar em Avançar para ter acesso ao seguinte:

![Classes do tipo área que compõem a cobertura terrestre](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/26-catalogo_de_servidores.png)

As classes que formam a cobertura terrestre devem ser selecionadas nesta janela com o uso dos botões presentes no meio da janela como já visto anteriormente.

![Seleção de classes](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/27-catalogo_de_servidores.png)

Clicando em Avançar passamos para o próximo passo como se pode ver abaixo.

![Seleção de linhas de cobertura terrestre](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/28-catalogo_de_servidores.png)

Da mesma forma, selecione as linhas que fecham a cobertura terrestre e clique em Avançar para ter acesso ao mostrado abaixo.

![Terminando o ajuste de cobertura terrestre](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/29-catalogo_de_servidores.png)

Para finalizar selecione quais delimitadores de fato fecham as áreas da cobertura terrestre clicando nas caixa de seleção mostradas na figura 28. Para finalizar clique em Terminar para voltar.

**Apagar ajuste**

A opção de apagar ajuste permite apagar os ajustes já criados, basta selecionar os ajustes que se deseja apagar e clicar em OK.

**Instalar ajustes nos bancos selecionados**

Permite instalar os ajustes já criados nos bancos selecionados.

**Desinstalar ajustes nos bancos selecionados**

Permite desinstalar os ajustes já criados nos bancos selecionados.

**Manipulando ajustes de permissão nos bancos de maneira individual**

É possível remover todas os ajustes de cobertura terrestre de um dado banco com por meio do menu que aparece ao se clicar com o botão direito no banco desejado, basta clicar em Uninstall all settings from selected database e confirmar a escolha. Isto pode ser visto na figura abaixo.

![Opções de cobertura terrestre para o banco selecionado](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/30-catalogo_de_servidores.png)

Ao se clicar em Manage settings from selected database é possível fazer a escolha do que se deseja instalar ou desinstalar do banco selecionado.

**Menu dos ajustes instalados**

Para se acessar o menu dos ajustes de cobertura terrestre é necessário clicar com o botão direito no ajuste instalado. O menu pode ser visto na figura a seguir.

![Menu de contexto dos ajustes de cobertura instalados](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/31-catalogo_de_servidores.png)

O menu contém as seguintes opções:
1. update selected setting: Permite modificar o ajuste de cobertura terrestre;
2. clone selected setting: Cria uma cópia do ajuste de cobertura terrestre. Funciona como uma criação, porém partindo de um ajuste já criado;
3. uninstall selected setting: Desinstala o ajuste do banco em que está instalado; e
4. delete selected setting: Faz o mesmo que a opção 3, porém remove o ajuste não sendo mais possível utilizá-lo.

**Importação/Exportação**

Funciona como já explicado em Importação/Exportação.

### Ajustes de Reclassificação

Esta aba permite que sejam criados ajustes de reclassificação de feições que permitem que feições de uma camada sejam reclassificadas (movidas) para outra camada de acordo com atributos já pré-estabelecidos pelo usuário. Estes ajustes são muito úteis durante a etapa de reambulação, onde o operador pode, de maneira automatizada, reclassificar feições desconhecidas com apenas um clique de um botão. Para se criar um ajuste deve-se primeiramente clicar em Criar Ajuste e selecionar um banco para ser usado como base. Com o banco base selecionado se tem acesso ao diálogo mostrado abaixo.

![Ajustes de reclassificação](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/32-catalogo_de_servidores.png)

A janela de configuração é dividida em partes (figura 32), quais sejam:

1. **Carregar arquivo**: Carrega um arquivo de configuração de reclassificação já existente
2. **Filtro**: Utilização de um filtro para rápida localização de uma feição na EDGV
3. **Classes da EDGV**: Classes da EDGV selecionada
4. **Atributos da classe**: Onde o usuário ajusta e define os valores dos atributos usados na reclassificação. Atributos marcados em vermelho são atributos obrigatórios
5. **Nome do botão**: Nome do botão de reclassificação para os ajustes efetuados
6. **Configuração de reclassificação**: Estrutura de botões criada pelo usuário.
7. **Tamanho do botão**: Seleciona o tamanho do botão que aparecerá na próxima janela, visa identificar melhor cada botão.
8. **Criar botões agrupados por categoria**: Permite que o usuário crie os botões agrupados por categorias para melhorar a organização dos mesmos.

Para iniciar uma nova configuração o usuário deve inicialmente selecionar as classes que se quer definir na configuração de reclassificação, para tanto, podemos usar o `Filtro` e buscar, por exemplo, a classe trecho rodoviário para que possamos criar botões para reclassificar rodovias federais (botão com nome BR) e rodovias estaduais (botão com nome RJ). Na figura abaixo vemos o caso da criação do botão BR. Após definir os valores dos atributos, basta ao usuário clicar no botão `Adicionar/Atualizar` logo abaixo dos atributos para chegar ao resultado da figura 33.

![Ajustes para rodovia federal](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/33-catalogo_de_servidores.png)

Seguindo em frente, podemos fazer o mesmo para rodovias estaduais para o Estado do Rio de Janeiro.

Finalizando a criação da configuração de reclassificação basta ao usuário clicar em OK. Agora o ajuste de reclassificação está disponível e pode ser visto clicando-se no botão em destaque na figura abaixo.

![Acessando o ajuste de reclassificação](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/34-catalogo_de_servidores.png)

**Apagar ajuste**

A opção de apagar ajuste permite apagar os ajustes já criados, basta selecionar os ajustes que se deseja apagar e clicar em OK.

**Instalar ajustes nos bancos selecionados**

Permite instalar os ajustes já criados nos bancos selecionados.

**Desinstalar ajustes nos bancos selecionados**

Permite desinstalar os ajustes já criados nos bancos selecionados.

**Manipulando ajustes de reclassificação nos bancos de maneira individual**

É possível remover todas os ajustes de cobertura terrestre de um dado banco com por meio do menu que aparece ao se clicar com o botão direito no banco desejado, basta clicar em Uninstall all settings from selected database e confirmar a escolha. Isto pode ser visto na figura abaixo.

![Opções de cobertura terrestre para o banco selecionado](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/35-catalogo_de_servidores.png)

Ao se clicar em Manage settings from selected database é possível fazer a escolha do que se deseja instalar ou desinstalar do banco selecionado.

**Menu dos ajustes instalados**

Para se acessar o menu dos ajustes de cobertura terrestre é necessário clicar com o botão direito no ajuste instalado. O menu pode ser visto na figura a seguir.

![Menu de contexto dos ajustes de cobertura instalados](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/2-catalogo_de_servidores/36-catalogo_de_servidores.png)

O menu contém as seguintes opções:

1. update selected setting: Permite modificar o ajuste de cobertura terrestre;
2. clone selected setting: Cria uma cópia do ajuste de cobertura terrestre. Funciona como uma criação, porém partindo de um ajuste já criado.
3. uninstall selected setting: Desinstala o ajuste do banco em que está instalado; e
4. delete selected setting: Faz o mesmo que a opção 3, porém remove o ajuste não sendo mais possível utilizá-lo.

**Importação/Exportação**

Funciona como já explicado em Importação/Exportação.

\pagebreak[1]

# Ferramentas de Banco de Dados
Para se iniciar a aquisicação de dados com o uso do padrão da EDGV é necessário que se crie inicialmente um banco de dados.

O plugin permite que sejam criados bancos de dados em PostGIS e em Spatialite, além de permitir gerenciamento de usuários dos bancos PostGIS criados.

![1-ferramentas_de_bd.png](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/3-ferramentas_de_bd/1-ferramentas_de_bd.png)

```diff - Observação: o nome do banco de dados, obrigatoriamente, deve ser em letras minúsculas.```

## Criar SpatiaLite

A criação de bancos de dados em SpatiaLite é feita a partir da seleção de:

- uma pasta de destino para o arquivo SQLite ( `Selecionar Pasta` );
- um sistema de referência espacial ( `Sistema de Coordenadas` );
- definição de um nome do arquivo SQLite( `Nome do Arquivo` ); e
- seleção da versão da versão da ET-EDGV ( `Versão EDGV` ) que será usada para a criação do banco de dados.

![2-ferramentas_de_bd.png](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/3-ferramentas_de_bd/2-ferramentas_de_bd.png)

## Criar PostGIS

_Observação: Caso se deseje acessar um banco de dados já criado em vez de criar um novo através do DSG Tools, é possível utilizar a ferramenta Adicionar camada PostGIS. As listas de domínio, no entanto, não poderão ser acessadas normalmente. Para tanto, basta configurar o servidor e carregar as camadas/categorias através do plugin no menu `Ferramentas de Camadas` ._

A criação de bancos de dados em PostGIS é feita a partir da seleção de:

- escolha de um servidor previamente cadastrado ( `Servidor:` ) ou crie um clicando em `Configurar Servidor` ;
- definição de um nome para o banco de dados ( `Banco de Dados:` );
- escolha de um sistema de referência espacial ( `SRS:` ); e
- seleção da versão da ET-EDGV ( `Versão da EDGV:` ) que será usada para a criação do banco de dados.

![3-ferramentas_de_bd.png](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/3-ferramentas_de_bd/3-ferramentas_de_bd.png)

## Criação de Banco de Dados em Lote

Visando os grandes produtores de geoinformação o DSGTools permite agora a criação de bancos de dados em lote, como se pode ver na figura abaixo, facilitando a criação de bancos para grandes projetos.

![4-ferramentas_de_bd.png](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/3-ferramentas_de_bd/4-ferramentas_de_bd.png)

Existem duas opções para criação de bancos em lote, elas são abordadas nos itens a seguir.

### Criar bancos de dados a partir de uma lista em um arquivo csv

A criação de bancos com esta opção é feita com a seleção de um arquivo csv com os nomes dos bancos que serão criados, seleção de um sistema de referência espacial, seleção da versão da EDGV e com as definições de sufixo e prefixo. A figura abaixo mostra o estado inicial do diálogo.

![5-ferramentas_de_bd.png](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/3-ferramentas_de_bd/5-ferramentas_de_bd.png)

O arquivo __.csv__ com os nomes dos bancos deve possuir um nome de banco por linha, como no exemplo abaixo:

                mi_2215_pcad

                mi_2216_pcad

                mi_2217_pcad

                    .

                    .

A figura abaixo mostra um exemplo de seleção de parâmetros para criação de bancos. Vale lembrar que caso os nomes dos bancos sejam MI's (como no exemplo acima) as molduras serão automaticamente criadas para agilizar o processo de criação de áreas de trabalho.

![6-ferramentas_de_bd.png](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/3-ferramentas_de_bd/6-ferramentas_de_bd.png)

### Criar bancos de dados baseados em um padrão autoincrementado

A criação de bancos com esta opção é feita com a seleção do número de bancos que se deseja criar, seleção de um sistema de referência espacial, seleção da versão da EDGV e com as definições de sufixo, nome base e prefixo. A incrementação dos bancos será feita inserindo, no nome do banco de dados, o número do banco que está sendo criado. A figura abaixo mostra o estado inicial do diálogo.

![7-ferramentas_de_bd.png](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/3-ferramentas_de_bd/7-ferramentas_de_bd.png)

Como resultado do exemplo da figura será criado os seguintes bancos de dados:
	    
                    projeto_ram1_2016

                    projeto_ram2_2016
	    
                    projeto_ram3_2016

A figura abaixo mostra um exemplo de seleção de parâmetros para a criação dos bancos de dados.

![8-ferramentas_de_bd.png](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/3-ferramentas_de_bd/8-ferramentas_de_bd.png)

\pagebreak[1]

# Ferramentas de Camadas
Tendo sido executada com sucesso a criação de um banco de dados, torna-se possível a manipulação de camadas. Este submenu do DSG Tools permite ao usuário carregar camadas por categoria e por classe, além de carregar estruturas auxiliares, ou seja, ajustes de cobertura terrestre. Esse menu pode ser acessado conforme mostrado na figura abaixo.

![ferramentas de camadas 1](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/4-ferramentas_de_camadas/camadas1.png)

## Carregar camadas

O carregar camadas permite que camadas de diversos bancos de dados sejam carregados simultaneamente. A figura abaixo mostra o diálogo de carregamento vazio.

![ferramentas de camadas 2](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/4-ferramentas_de_camadas/camadas2.png)

Inicialmente deve ser feito a seleção dos bancos de dados desejados (podendo ser PostGIS ou Spatialite). Vamos supor o carregamento de camadas de bancos EDGV 2.1.3 para o servidor "local". Isso pode ser visto na figura abaixo.

![ferramentas de camadas 3](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/4-ferramentas_de_camadas/camadas3.png)

Podem ser selecionados múltiplos bancos, no caso da figura abaixo serão selecionados os 2 bancos existentes para carregamento. Usando os botões >>, >, <, << é possível, respectivamente, carregar todas os bancos, carregar somente os selecionados, descarregar selecionados e descarregar todos os bancos previamente carregados. Com a seleção, é possível ver logo abaixo a opção de visualização de classes ou categorias. Isso é feito com a marcação de "Mostrar classes" ou "Mostrar categorias". Neste exemplo serão carregadas camadas por categoria como se pode ver na figura abaixo.

![ferramentas de camadas 4](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/4-ferramentas_de_camadas/camadas4.png)

Da mesma forma como a seleção de bancos de dados, a seleção de categorias e classes funciona com o uso dos botões >>, >, <, << presentes na parte inferior do diálogo, onde é possível, respectivamente, carregar todas as categorias/classes, carregar somente uma categoria/classe, descarregar uma categoria/classe e descarregar todas as categoria/classe previamente carregadas.

Com a seleção pronta, deve ser definido as primitivas que se desejam carregar, inicialmente todas estão marcadas. Há ainda a possibilidade de se carregar somente camadas com elementos para evitar a carga completa do banco. Também é possível somente carregar camadas pai (camadas do topo da hierarquia conforme previsto na ET-EDGV) e também é possível selecionar estilos, previamente instalados, que se desejam carregar juntamente com as camadas. No caso da figura xx serão carregadas todas as categorias dos bancos selecionados, mas somente as classes que já possuem elementos.

![ferramentas de camadas 5](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/4-ferramentas_de_camadas/camadas5.png)

## Carregar estrutura auxiliar

Este menu permite que ajustes de cobertura terrestres sejam carregados como camadas no QGIS para que o usuário possa realizar a aquisição de centróides e linhas delimitadoras. Ao ser selecionado o usuário verá o seguinte diálogo.

![carregando estrutura auxiliar](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/4-ferramentas_de_camadas/camadas6.png)

Basta selecionar o banco desejado e caso haja um ajuste de cobertura definido para ele será possível vê-lo como na figura mostrada abaixo.

![mostrando ajuste de cobertura terrestre](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/4-ferramentas_de_camadas/camadas7.png)

Clicando-se em OK, o DSGTools carregará a estrutura auxiliar como se pode ver na figura abaixo.

![estrutura auxiliar carregada](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/4-ferramentas_de_camadas/camadas8.png)

\pagebreak[1]

# BDGEx
O submenu "BDGEx" permite acesso direto ao Banco de Dados Geográficos do Exército a partir do QGIS.

O plugin permite a visualização de:

* __Cartas Topográficas__: Estão disponíveis as cartas topográficas nas escalas 1:250.000 a 1:50.000 em camada única, além da visualização da disponibilidade de cartas na escala 1:25.000;
* __Camadas de cobertura__: Estão disponíveis as coberturas terrestres Landsat 7 e RapidEye; e
* __Índices de Produtos__: Arquivos raster ilustrando as cartas topográficas e vetoriais disponíveis no BDGEx do território brasileiro nas escalas 1:25.000 a 1:250.000.

![acesso ao BDGEx pelo DSG Tools](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/5-bdgex/bdgex1.png)

\pagebreak[1]

# Ferramentas de Produção
O DsgTools está construindo um conjunto de ferramentas de produção que possam auxiliar os usuários em suas atividades de produção de geoinformação. Abaixo é possível acessar a primeira ferramenta disponível. A ferramenta de reclassificação de feições.

![Ferramentas de Produção no DSG Tools](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao1.png)

## Realizar Validação de Banco de Dados

As ferramentas de validação atualmente disponíveis são capazes de identificar e resolver diversos problemas geométricos que ocorrem no processo de produção de geoinformação vetorial. Essas ferramentas são um primeiro passo na garantia da qualidade geométrica. Elas podem ser acessadas pelo menu principal ou pelo botão ![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/botao.png). Nos itens seguintes será mostrado o objetivo de cada ferramenta e como usá-las.

### Visão Geral

O primeiro passo para usar as ferramentas de validação é selecionar o banco de dados EDGV que se deseja validar geometricamente. Isso se faz clicando no botão "Abrir" como se pode ver na figura 55.

![escolhendo um banco](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao2.png)

Com a seleção do banco de dados desejado é possível ver a lista de processos disponíveis. Atualmente existem 20 processos disponíveis. Na próxima seção serão analisados, em detalhes, cada um desses processos.

### Processos Disponíveis

Todos os processos funcionam em todas as camadas existente no banco de dados selecionado. Existem processos de identificação de erros e processos de correção de erros.

Os processos de identificação apenas levantam flags (erros marcados para posterior análise do operador) enquanto que os processos de correção executam modificações nas camadas, deixando-as em modo edição para posterior análise do operador. Caso tudo esteja conforme o esperado, o operador pode salvar as modificações e prosseguir com a validação.

A figura seguinte mostra os processos disponíveis e o botão para rodar os processos em destaque.

![processos disponíveis](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao3.png)

Todos os processos necessitam de parâmetros para serem executados, eles são diferentes de acordo com cada processo a menos da seleção de classes. Os processos podem ser rodados em apenas um conjunto de classes, permitindo ao usuário do DSGTools mais rapidez na correção de problemas específicos de uma dada classe.

__Colar camada em camada__

Este processo atrai uma camada para outra camada, ou seja, funciona entre camadas. Este processo é util para garantir a resolução de problemas de sobreposição e vazios (gaps) entre as camadas selecionadas. O processo necessita que uma classe seja determinada como referência, desta forma todas as feições da outra classe serão atraídas para a referência. A figura abaixo mostra problemas de vazio entre camadas.

![problemas de gap e sobreposição](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao4.png)

Para resolver este problema o processo será rodado com os parâmetros presentes na figura abaixo.

![parâmetros do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao5.png)

O resultado pode ser visto na figura abaixo.

![problema resolvido](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao6.png)

__Colar geometrias__

Processo que usa o GRASS de forma semelhante ao "Limpar geometrias", porém ele apenas executa o snap. Este processo funciona dentro de uma camada e não entre camadas. Na figura abaixo podemos ver uma geometria com erro de aquisição.

![geometria com erro](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao7.png)

Após rodar o processo o resultado é o seguinte com os parâmetros da figura 61 temos o resultado apresentado na figura 62.

![parâmetros do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao8.png)

![geometria após o Colar (Snap)](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao9.png)

__Colar linhas na moldura__

O processo de colar linhas na moldura prolonga linhas e faz o snap das mesmas para a moldura do produto. O processo densifica a moldura criando novos vértices nela que são usados no processo de fechamento de áreas usado no processo "Fechar polígonos de Cobertura Terrestre". Da mesma forma como o processo de identificação de linhas pequenas é necessário que o operador informe a tolerância para o processo e as classes que serão processadas no diálogo mostrado abaixo.

![parâmetros do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao10.png)

O funcionamento do processo trabalha em situações como a presente na figura 64.

![funcionamento do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao11.png)

Gerando o resultado presente na figura 65.

![resultado do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao12.png)

__Colar na grade__

Este processo funciona com o uso da função ST_SnapToGrid do PostGIS, que cola todos os pontos da geometria num grid regular. O objetivo desta ferramenta é ajustar a precisão das coordenadas. Ele é essencial para que os processamentos topológicos corretamente, para garantir que, por exemplo, duas geometrias se toquem de fato.

Sem o uso desse processo, mesmo que duas geometrias teoricamente se toquem (por terem sido adquiridas com o snap do QGIS ligado), não é possível obter o resultado esperado de uma relação de "toca" por exemplo.

Resumindo, esse processo deve ser rodado para, por exemplo, transformar uma coordenada com 17 casas decimais para uma coordenada com apenas 3 casa decimais (ficando limitada aos milímetros, o que é suficiente).

Os parâmetros desse processo são os presentes na figura abaixo.

![parâmetros do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao13.png)

__Desagregar geometrias__

Esse processo separa multigeometrias facilitando o processamento das mesmas pelo banco de dados. Ou seja, caso se tenha um arquipélago com um único ID no banco de dados, eles serão separados criando um ID para cada ilha componente do arquipélago.

__Fechar polígonos de Cobertura Terrestre__

Para este processo funcionar é necessário que já haja uma configuração de cobertura terrestra já existente para o banco de dados selecionado. O processo de configuração de cobertura terrestre pode ser visto em Cobertura Terrestre.

O processo funciona realizando a criação de polígonos delimitados por feições lineares conforme estipulado na configuração de cobertura terrestre. Para cada área criada é feita a verificação da existência ou não de centróides (feições pontuais que contém os atributos da área delimitada). Caso haja apenas um centróide todos os atributos são copiados para a classe correspondente, finalizando a criação do polígono componente da cobertura terrestre. Caso não haja centróide ou haja centróides conflitantes em uma mesma área há a criação de flags para posterior intervenção do operador.

A figura 67 mostra um exemplo de uso da ferramenta.

![comparativo antes e depois do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao14.png)

__Forçar validade de geometrias__

![comparativo antes e depois do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao15.png)

Esse processo funciona com o uso da função ST_MakeValid do PostGIS. Ele roda em todas as feições levantadas pelo processo "Identificar geometrias inválidas". A figura 68 mostra o antes e depois do processo para um caso de auto interseção.

![comparativo antes e depois do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao16.png)

__Identificar geometrias duplicadas__

Processo que identifica geometrias repetidas no banco de dados. Para cada geometria duplicada é levantada uma flag.

__Identificar geometrias inválidas__

Este processo funciona com o uso da função ST_IsValid do PostGIS. Sendo assim, polígonos com auto interseção ou conforme os presentes na figura 69 são inválidos e, portanto, identificados por meio de flags.

![comparativo antes e depois do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao17.png)

__Identificar geometrias não simples__

O processo funciona gerando flags para geometrias não simples. O conceito pode ser visto na figura 70 onde os elementos (b) e (d) são não simples e os elementos (a) e (c) são simples.

![comparativo antes e depois do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao17.png)

__Identificar linhas pequenas__

Este processo funciona de maneira simples, ele apenas identifica, de acordo com um comprimento limite, linhas pequenas e levanta flags para cada uma delas.

__Identificador de vértices próximos a arestas__

Este processo necessita da entrada de uma tolerância pelo operador para identificar os vértices que são considerados errôneos por estarem muito próximo a arestas. A entrada da tolerância é feita por meio da janela da figura 71 que é mostrada ao operador no momento da execução do processo.

![parâmetros do processo Vértices Próximos a Arestas](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao18.png)

O funcionamento pode ser exemplificado com o uso da feição mostrada na figura 72. O vértice em destaque com o quadrado amarelo será identificado e levantado como flag por estar a uma distância menor que a tolerância da aresta presente logo abaixo dele.

![funcionamento do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao19.png)

__Identificar áreas pequenas__

Processo que funciona exatamente como o "Identificar linhas pequenas", porém a tolerância usada é a área mínima a ser usada.

__Identificar ângulos fora de limites__

Este processo funciona identificando vértices de feições do tipo linha e área que formam ângulos fora de um limite pré-estabelecido. Este limite deve ser entrado pelo operador no momento de execução do processo. Na figura 73 pode-se ver a entrada do valor de 10° como limite.

![parâmetros do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao20.png)

Considere que as feições analisadas são conforme a figura 74.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao21.png)

Quando finalizado, o processo levantará flags para posterior intervenção do operador marcando os vértices mostrados na figura 75.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao22.png)

__Limpar geometrias__

Este processo funciona com o uso do GRASS, executando os seguintes passos:

- carregamento na estrutura do GRASS com o uso do snap conforme os parêmetros informados pelo operador;
- quebra de linhas/limites em interseções e também quebra de linhas/limites que formam um loop colapsado;
- remoção de pequenos ângulos (tão pequenos que são medidos como 0°); e
- remoção de pontas soltas.

Resumindo, problemas como os presentes na figura 76 são resolvidos automaticamente gerando os resultados presentes na figura 77.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao23.png)

__Limpeza Topológica__

Este processo é muito semelhante ao processo Limpar geometrias, porém este processo funciona com a criação de uma camada unificada, para que faça uso da topologia do GRASS, que será usada para executar a limpeza conforme descrita no processo Limpar geometrias.

Os efeitos do processo podem ser vistos na figura a seguir, que representa o estado inicial das camadas selecionadas.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao24.png)

Abaixo pode-se ver os parâmetros usados neste exemplo.

![parâmetros do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao25.png)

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

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao26.png)

Os parâmetros para a execução desse processo são os presentes mostrados na figura abaixo.

![parâmetros do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao27.png)

No caso da figura mostrada anteriormente, o resultado é o visto na figura a seguir.

![resultado do processo](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao28.png)

__Verificador de regras espaciais__

Este processo necessita de uma configuração de regras topológicas para funcionar. Essa definição de regras é feita por meio da aba "Regras" na Caixa de ferramentas de validação. O acesso ao editor de regras é feito por meio do botão "Mostrar editor de regras espaciais". Ao se clicar nesse botão o diálogo presente na figura 78 será mostrado.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao28.png)

A edição de regras é bem simples, tudo é feito a partir de seleções nos campos mostrados na figura 79.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao29.png)

Ao fim da seleção dos valores de "Camada #1", "Necessidade", "Predicado espacial", "Camada #2" e "Cardinalidade" deve-se clicar em "Inserir Regra" para adicioná-la a lista de regras já existentes. Da mesma forma, é possível remover regras clicando-se em uma já existente e posteriormente clicando em "Remover Regra". Ao término do processo deve-se clicar em "Ok" para salvar a configuração de regras.

Agora resta ao operador rodar o processo para que sejam levantadas flags para cada erro levantado no verificação das regras.

__Reforçador de Regras Espaciais__

O reforçador de regras espaciais roda em tempo real testando as regras de relacionamento topológico para a camada corrente que está em modo edição no QGIS. Este processo funciona como o "Verificador de regras espaciais", porém gera flags em tempo real. O reforçador foi implementado tendo em vista que existe ferramenta semelhante no Gothic e, segundo os operadores entrevistados, este processo é muito útil na validação de uma carta.

A ativação do reforçador é feita por meio da aba "Regras" ao clicar-se em "Iniciar/Parar Reforçador de Regras Espaciais" como se pode ver na figura 80.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao30.png)

A partir da ativação do reforçador, cada evento de edição na camada executado pelo operador vai disparar os testes topológicos e, caso haja erros, serão levantadas flags.

### Verificando as flags levantadas pelos processos

A aba "Flags" possui a tabela de flags levantada por cada processo de validação para o banco de dados selecionado. Na figura 81 vemos um exemplo de flags levantadas para o processo "Identificador de vértices próximos a arestas"

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao31.png)

Na tabela de flags é possível ver a classe onde foi levantada a flag, o id da feição que deu origem a flag, a motivo da flag ter sido levantada, uma coluna que futuramente será usada para marcar se a flag já foi corrigida pelo operador e a dimensão da flag (ponto – 0, linha – 1, área – 2).

Para visitar a flag para inspeção do operador basta que seja clicado o botão direito do mouse em uma das flags para ver um menu com a opção "Zoom para a flag" como se pode ver na figura 82. Isso irá carregar a camada de flags e centralizará a visualização do QGIS na flag selecionada exatamente como se pode ver na figura 82.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao32.png)

### Histórico de Validação

O histórico permite ao operador verificar todas as execuções de processos de validação informando nome do processo, o log do processo, o estado do processo ao término da execução e a data/hora do processo. O histórico é acessado pelo botão "Abrir Histórico" presenta na aba "Processos". A figura 83 mostra um exemplo de histórico.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao33.png)

## Ferramenta de (Re)Classificação de Feições

### Criando uma configuração de reclassificação

[Vide Criar Ajuste](https://github.com/lcoandrade/DsgTools/wiki/Cat%C3%A1logo-de-Servidores#ajustes-de-reclassifica%C3%A7%C3%A3o)

### Utilizando um ajuste de reclassificação

Ao se iniciar a ferramenta se tem acesso ao seguinte diálogo.

![janela inicial do reclassificador](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao34.png)

O primeiro passo é selecionar o banco de dados para se usar o reclassificador. Com isso feito é possível ter acesso ao diálogo abaixo. Clicando-se na área em destaque é possível minimizar o seletor de bancos de dados.

![banco selecionado](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao35.png)

O pŕoximo passo é selecionar ou criar um ajuste de reclassificação. O Botão Ajustar permite que se crie um ajuste conforme já abordado neste manual. Sendo assim, partiremos para a seleção de um ajuste. Para tanto, basta clicar em Selecionar configuração gravada (opcional). No caso vamos selecionar o ajuste previamente criado neste manual. Com isso temos acesso ao seguinte:

![ajuste de reclassificação selecionado](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao36.png)

### Usando os botões criados

Vamos agora usar a configuração de reclassificação que criamos. Vamos supor que já tenhamos uma camada no QGIS de rodovias desconhecidas como se pode ver na figura 87. Agora é necessário selecionar o tipo de reclassificação:

* Modo de aquisição de feições: permite que feições sejam adquiridas em tempo real com atributação automática de acordo com o botão selecionado; e
* Modo de Reclassificação de Feições: permite que feições previamente criadas em outras camadas sejam reclassificadas (movidas) para outra classe conforme as configurações do botão clicado.

Inicialmente vamos usar o Modo de Reclassificação de Feições.

![exemplo do Modo de Reclassificação de Feições](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao37.png)

Vamos supor que a BR-116 e a RJ-145 são as rodovias presentes na camada. Sendo assim, para reclassificar a BR-116, devemos inicialmente selecionar sua feição, como se pode ver na figura 88.

![selecionando a feição a ser reclassificada](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao38.png)

Ao se clicar no botão BR a classe correspondente da EDGV será automaticamente carregada no QGIS mostrando a feição já reclassificada como se pode ver na figura 89.

![resultado da reclassificação](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao39.png)

Repetindo o processo para a RJ-145 chega-se ao resultado visto na figura .Finalizando, é possível ver a tabela de atributos das feições reclassificadas como se pode ver na figura 90.

![reclassificando a RJ-145](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao40.png)

O Modo de Aquisição de Feições inicia a ferramenta "Adicionar feição" e suprime a janela de atributação da feição pois tudo já está definido conforme o botão selecionado. Sendo assim, é possível se adiquirir feições com mais velocidade.

## Criar Moldura

``` diff
- Observação: Em caso de se usar BD Spatialite, em vez de selecionar a conexão, é feita a seleção do arquivo SQLite.
```

Aqui é possível ver um vídeo mostrando como realizar a criação de molduras. Para maiores detalhes conceituais existem, abaixo do vídeo, os conceitos relacionados.

[![criando moldura pelo DSG Tools](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/youtube/sVZNHka-r2g.jpg)](http://www.youtube.com/watch?v=sVZNHka-r2g)

A funcionalidade de criar moldura permite a criação de uma área de trabalho para a carta que será trabalhada de acordo com o índice de nomenclatura informado pelo usuário (INOM). É possível ainda utilizar o campo MI (mapa índice) ou MIR (mapa índice reduzido). Da mesma forma é possível utilizar o campo MIR (mapa índice reduzido) para que automaticamente o campo INOM seja ajustado.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao41.png)

O banco de dados selecionado será utilizado para a criação da moldura. No caso do PostGIS a moldura fica presente na camada `aux_moldura_a` presente no schema público ( `public` ). No caso do Spatialite a moldura fica salva diretamente na camada `aux_moldura_a` . 

## Construir Estruturas Complexas

``` diff
- Observação: Esta ferramenta não é acessada pela aba "DSG Tools" no QGIS. Caso este menu não esteja aberto, marcar a caixa `Complexo` no menu `Exibir` -> `Painéis`. 
```

Aqui é possível ver um vídeo mostrando como realizar a manipulação de feições complexas. Para maiores detalhes conceituais existem, abaixo do vídeo, os conceitos relacionados.

[![criando de feições complexas pelo DSG Tools](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/youtube/8TqNY5XYg_Q.jpg)](http://www.youtube.com/watch?v=8TqNY5XYg_Q)

O plugin DSG Tools permite a manipulação de feições complexas. Todo o procedimento é feito pelo uso da janela presente no canto inferior esquerdo da janela principal do QGIS. Para que esta funcionalidade seja melhor aproveitada é recomendado que seja instalado o plugin Multiple Layer Selection que permite que feições presentes em diversas camadas sejam selecionadas caso estejam sendo desenhadas no canvas do QGIS independente de seleção de camadas. 

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao42.png)

< REVISÃO!!! >
Inicialmente as camadas que serão trabalhadas devem ser carregadas no QGIS com o uso do Carrega por Classe ou do Carrega por Categoria. Os bancos de dados referentes às camadas carregadas serão listados no campo  `Banco de Dados`  ao se clicar no botão  `Carrega Bancos` . Um dos bancos de dados listados deve ser selecionado, este banco de dados será utilizado para criar/gerenciar os complexos. Posteriormente uma classe de complexos deve ser selecionada no campo `Classe Complexa` .

Com o banco e a classe complexa selecionados é possível gerenciar (botão  `Gerenciar` ) os complexos. Neste diálogo é possível criar, remover e atualizar os complexos existentes como se pode ver na figura abaixo.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao42.png)

Com a criação/atualização com sucesso de um complexo é possível que feições sejam associadas a ele. Primeiramente as feições que se deseja associar devem ser selecionadas. O complexo que se deseja associar deve ser selecionado na árvore de complexos presente no diálogo. Posteriormente é necessário clicar o botão  `Associar` . 

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao43.png)

O resultado de uma associação feita com sucesso pode ser visto na figura abaixo.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao44.png)

 De forma correlata é possível desassociar feições de um complexo clicando-se no botão  `Desassociar` .

Como funcionalidade de inspeção é possível se utilizar o botão  `Aproximar`  para realizar o zoom na feição complexa levando em consideração o retângulo envolvente de todas as feições associadas ao complexo em questão. 

## Linha Cotadora

A linha cotadora permite que sejam atribuídos valores de cota para curvas de nível de maneira simples e eficiente. Para usar a ferramenta ser utilizada o usuário deve clicar no botão  `Linha Cotadora`  diretamente na barra de ferramentas pelo menu  `Ferrametas DSG-Ferramentas Vetoriais-Linha Cotadora` . Também é possível acessar a ferramenta pelo ícone apresentado na figura abaixo.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao45.png)

Ao se clicar no botão da ferramenta uma nova janela aparecerá na parte inferior da área de desenho do QGIS. Nesta janela o usuário deverá definir qual a camada de curva de nível, qual o campo que deverá ser atualizado e definir o espaçamento das cotas.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao46.png)

Abaixo pode-se ver um exemplo de ajustes para camadas de curvas de nível criadas em bancos pelo DsgTools.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao47.png)

Ao se clicar no botão, a ferramenta de linha cotadora estará ativa. Ela funciona de maneira similiar a ferramentas de medição de distâncias. O usuário deve clicar na tela e criar uma linha. A linha é encerrada com o botão direito do mouse. Deve-se ter em consideração que a primeira curva de nível utilizada já deve ter a sua cota definida pelo usuário. Isso ocorre pois a primeira linha é usada como referência para a atualização das outras curvas de nível.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao48.png)

Havendo sucesso a seguinte mensagem aparecerá na tela.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao49.png)

## Visualizador de Codelist e Valores

< PÁGINA AUSENTE >

## Ferramenta de Área Mínima

Esta é uma ferramenta voltada para a aquisição vetorial de acordo com a ET-ADGV. Ela permite que o operador defina a escala do produto e defina a área mínima a ser adquirida. Também é possível escolher a forma geométrica que auxiliará o operador (círculo ou quadrado). A ferramenta pode ser acessada pelo seguinte botão ![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/botao_area_minima.png) a imagem presente na barra de ferramentas do DSGTools.

Ao clicar no botão será possível ver o seguintes botões:

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao50.png)

Ao se definir os parâmetros e clicando-se em ![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/botao_area_minima.png) é possível ver a forma selecionada sendo desenhada sobre a área de desenho do QGIS. Qualquer feição completamente dentro da forma deve ser adquirida como ponto, caso contrário, deve ser adquirida como área. Na figura é possivel ver um exemplo de parâmetros. 

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao51.png)

Na figura vemos um exemplo de uso ao se medir se a construção em questão deve ser adquirida como área ou ponto.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao52.png)

## Ferramenta de Inspeção de Feições

 Esta ferramente é útil para o operador responsável pela revisão. Ela permite que cada feição de uma camada seja inspecionada em sequência gerando aumento de produtividade. Seu uso é simples e apenas necessita que o operador clique no botão ![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes.png) presente na barra de ferramentas do DSGTools.

Ao clicar no botão será possível ver o seguintes botões: 

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao53.png)

Ao se definir os parâmetros e clicando-se em ![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes2.png) ou ![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/botao_ferramenta_insp_feicoes3.png) é possível iterar sobre as feições. Também é possível definir a escala de trabalho e o ID da feição manualmente, assim como iterar somente sobre as feções selecionadas da camada atual. 

## Ferramenta de Gerência de Estilo

 Esta ferramenta é útil para alterar os estilos que estão em uso em um dado banco de dados. Funciona de maneira simples e pode ser inicialmente acessada por meio do botão ![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/botao_gerencia_estilo.png) . Ao clicar no botão será possível ver o seguinte:

Ao clicar no botão será possível ver o seguintes botões:

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao54.png)

Inicialmente o usuário deve selecionar o banco de dados no qual deseja gerenciar estilos por meio do botão Selecione o Banco de Dados. Caso seja necessário, é possível atualizar a lista de bancos por meio do botão ![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/botao_gerencia_estilo2.png). Após a seleção do banco estar concluída resta selecionar o estilo desejado ao se clicar no botão Selecionar estilo. Isto pode ser visto na figura seguinte.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/producao55.png)

Posteriormente, para finalizar, basta clicar em ![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/6-ferramenta_de_producao/botao_gerencia_estilo3.png) para atualizar a renderização dos novos estilos no QGIS. 

\pagebreak[1]

# Ferramentas Militares do DSG Tools
São ferramentas específicas para o Exército Brasileiro que pode ser instaladas por meio de arquivos próprio. São de uso não ostensivo.

\pagebreak[1]

# Ferramentas para Imagens
## Processador de Imagens em Lote

O Processador de Imagens em Lote permite que um conjunto de imagens selecionada pelo usuário seja processada automaticamente. Para tanto, o usuário pode adicionar imagens individualmente através do botão  `Adicionar` . Também é possível selecionar pastas através do botão  `Adicionar diretório` . Havendo necessidade imagens selecionadas podem ser removidas através do botão  `Remover` .

![ferramentas de processamento em lote do DSG Tools](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/8-ferramentas_para_imagens/imagens1.png)

Após a seleção das imagens resta ao usuário selecionar a melhoria de contrate, caso necessário, o sistema de referência espacial através do botão  `SCR`  e o tipo de raster da saída. O tipo Byte se refere a imagens 8 bits.

Estando tudo selecionado é só clicar em  `Pesquisar`  para selecionar a pasta de saída e clicar em  `Ok` . 

\pagebreak[1]

# Ferramentas de Inventário
O plugin DSG Tools permite que seja feito um inventário de todas os dados geoespaciais que sejam suportados pelo GDAL/OGR. Essa ferramenta permite que o usuário escolha entre criar um arquivo CSV ou um arquivo SHP, com o caminho completo de todos os arquivos inventariados, o tamanho do arquivo, data do arquivo e extensão do mesmo. O arquivo gerado é carregado no QGIS após processamento de maneira automática.

Após o carragamento do arquivo de inventário é possível que seja feita o carregamento individual dos arquivos inventariados no QGIS atráves de duas ações de atributos do QGIS, Load vector Layer e Load Raster Layer.

Caso a opção  `Buscar somente arquivos georreferenciados`  esteja marcada, além dos dados citados acima, é fornecido o bounding box dos arquivos inventariados no SHP gerado e carregado no QGIS.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/9-ferramentas_de_inventario/inventario1.png)

Inicialmente devem ser preenchidos os campos  `Diretório Pai:`  e  `Arquivo de saída:` . Posteriormente o usuário deve indicar se deseja procurar somente alguns formatos ou buscar todos os formatos suportados pela GDAL/OGR excluindo-se os formatos indicados. É possível se fazer isso clicando em  `Excluir os seguintes formatos ou Buscar somente os seguintes formatos` . Com essa indicação o usuário deve criar a lista de formatos que serão levados em consideração na pesquisa. A inserção de extensões que serão levadas em consideração é feita com o clique do botão direito do mouse no campo abaixo.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/9-ferramentas_de_inventario/inventario2.png)

Clicando-se com o botão direito na área mostrada acima é possível inserir formatos para serem excluídos da pesquisa como se pode ver na figura abaixo.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/9-ferramentas_de_inventario/inventario3.png)

Após clicar em  `Inserir Extensão`  uma janela permitirá que o formato desejado seja inserido na lista de formatos considerados. Isso pode ser visto na figura abaixo.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/9-ferramentas_de_inventario/inventario4.png)

Caso o usuário deseje remover alguma extensão marcada para ser considerada é só clicar com o botão direito no formato para que o menu  `Remover Extensão`  apareça, restando ao usuário somente clicar no menu para excluir o formato.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/9-ferramentas_de_inventario/inventario5.png)

Também é possível que os arquivos inventariados sejam copiados para uma pasta de destino. Desta forma, além de ser feito o inventário é possível que os arquivos sejam levados para uma única pasta para posterior organização. Esta possibilidade é feita com a marcação desta opção em  `Copiar arquivos` .

Após a realização do inventário o arquivo gerado é carregado na árvore de camadas do QGIS. Ao se abrir a tabela de atributos é possível ver todos os arquivos que foram inventariados. Clicando-se com o botão direito em cima de um dos atributos (arquivo inventariado) é possível que seja feito o carregamento do mesmo ao se clicar em  `Load Vector Layer` ou  `Load Raster Layer` .

\pagebreak[1]

# Instalador de Modelos e Scripts
O plugin DSG Tools permite que sejam instalados modelos e scripts que podem ser usados na Caixa de Ferramentas de Processamento do QGIS.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/10-instalador_de_modelos_scripts/scripts1.png)

O usuário deve clicar nos items que deseja instalar. Posteriormente é só clicar em OK e esperar o recarregamento da Caixa de Ferramentas de Processamento do QGIS. O Botão restaurar limpa a seleção previamente feita.

\pagebreak[1]

# Converter Banco de Dados
O DsgTools permite que sejam feitas conversões de bancos de dados EDGV criados por ele. A conversão pode ser feita de PostGIS para Spatialite e de Spatialite para PostGIS.

Para converter o usuário precisa definir como será feita a conversão dos dados. Caso a conversão seja de PostGIS para Spatialite não há a necessidade de se escolher como a conversão será feita pois o PostGIS é um banco que garante a integridade de seus dados de acordo com o previsto na EDGV. Caso a conversão seja feita de Spatialite para PostGIS o usuśrio deve escolher como proceder durante a conversão. Nesse caso existem duas opções:

- somente converter o que estiver estritamente compatível com a EDGV; e
- os dados executando um reparação de dados defeituosos (Usar valores padrão e -9999 para os dados que devem ser não nulos)

Para iniciar uma conversão o usuário deve escolher entre um dos dois tipos disponíveis, postgis2spatialite ou spatialite2postgis, como se pode ver na figura abaixo.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/11-conv_bd/converter1.png)

Com a escolha feita, deve se escolher o banco de entrada e o banco de saída. Deve se lembrar que  `os bancos devem estar previamente criados` .

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/11-conv_bd/converter2.png)

Com os bancos de entrada e saída definidos só resta clicar em  `Converter`  e esperar o processamento. Dependendo do tamanho o banco o processo pode levar diversos minutos. Após a conversão aparecerá um resumo das atividades executadas para o usuário verificar se tudo foi convertido corretamente.

![](/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/11-conv_bd/converter3.png)

\pagebreak[1]

# Requisitos Mínimos do Plugin DSG Tools
São necessários ao funcionamento adequado do plugin os seguintes programas:

- [ <img src="/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/12-requisitos/qgis.png" width="32"> QGIS (2.14.1 ou superior) ](http://www.qgis.org/en/site/)
- [ <img src="/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/12-requisitos/postgresql.png" width="32"> PostgreSQL (9.3 ou superior) ](http://www.postgresql.org/)
- [ <img src="/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/12-requisitos/postgis.png" width="32"> PostGIS (2.0 ou superior) ](http://postgis.net/)
- [ <img src="/home/proc/Documentos/projetos/conversao_manual_pdf/DsgTools.wiki/imagens/12-requisitos/spatialite.png" width="32"> SpatiaLite (4.2.0 ou superior) ](https://www.gaia-gis.it/fossil/libspatialite/index)

Para um melhor funcionamento é recomendado o uso do Plugin Multiple Layer Selection. Ele permite a seleção em múltiplas camadas, o que facilita a criação de feições complexas:


- [ ```diff + Erro ao mostrar a imagem Multiple Layer Selection (0.3 ou superior) ``` ](http://plugins.qgis.org/plugins/MultipleLayerSelection/)

__Usuários de Linux__

É necessário que se instale uma dependência para o funcionamento do plugin em Linux: a python-qt4-sql , a libqt4-sql-psql e a libqt4-sql-sqlite . Que pode ser instalada da seguinte forma:

- `sudo apt-get install python-qt4-sql`
- `sudo apt-get install libqt4-sql-psql`
- `sudo apt-get install libqt4-sql-sqlite` 

\pagebreak[1]
