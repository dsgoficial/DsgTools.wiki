Abaixo, tem-se informações acerca das ferramentas de servidores disponibilizadas pelo DsgTools.

![ferramentas de catálogo de servidores.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/1-catalogo_de_servidores.png)


## Configurar Servidores

Aqui é possível ver um vídeo mostrando como realizar a configuração de servidores. Para maiores detalhes conceituais existem, abaixo do vídeo, os conceitos relacionados.

[![Configurar Sevidor 1](http://img.youtube.com/vi/7jUluKrOz44/0.jpg)](http://www.youtube.com/watch?v=7jUluKrOz44)

Para se iniciar o uso do plugin os servidores de banco de dados devem ser catalogados. Este catálogo é feito no menu:

`Ferramentas DSG` > `Catálogo de Servidores` > `Configurar Servidor`

A janela a seguir é onde são listados os servidores configurados. É possivel se adicionar ( `Adicionar` ), remover ( `Remover` ), editar ( `Editar` ) e testar ( `Testar` ) uma nova conexão.

![janela de configuração de bancos de dados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/2-catalogo_de_servidores.png)

A janela a seguir é aberta quando se clica em `Adicionar` ou `Editar` . Deve-se preencher um nome para a identificação do servidor (a critério do usuário), o endereço do servidor (endereço IP ou localhost em caso de servido local), a porta de acesso, além de usuário e senha de acesso.

![adicionando uma conexão com servidor.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/3-catalogo_de_servidores.png)

Quando configurado, o servidor aparecerá na lista de servidores conforme a imagem a seguir. Após a configuração, é possível testar a conexão clicando-se em `Testar` .

![conexão com servidor criado.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/4-catalogo_de_servidores.png)

## Gerenciar bancos de dados de um servidor

Por meio desta ferramenta, um administrador de bancos de dados pode gerir bancos de dados criados _ou não_ pelo DsgTools, clicando em `Ferramentas DSG` > `Catálogo de Servidores` > `Gerenciar bancos de dados de um servidor` . A figura 5 mostra o estado inicial da ferramenta.

![ferramenta de gestão de bancos de dados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/5-catalogo_de_servidores.png)

O primeiro passo para iniciar o gerenciamento é selecionar um servidor. Após isso deve-se selecionar os bancos que serão gerenciados (múltiplos bancos podem ser selecionados simultaneamente).

Após selecionar um servidor, deve ser escolhida uma versão de banco de dados. O DSTools permite trabalhar com bancos ET-EDGV 2.1.3, ET-EDGV Fter 2ª Edição e bancos não ET-EDGV. Desde a versão 3.0 o DSGTools permite acesso a qualquer banco PostGIS, tornando o DsgTools uma ferramenta genérica no que diz respeito a bancos PostGIS. A figura mostra o caso da seleção de bancos EDGV 2.1.3.

![seleção de bancos EDGV 2.1.3.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/6-catalogo_de_servidores.png)

Os botões em destaque no meio do diálogo acima permitem, respectivamente, gerenciar tudo, gerenciar somente os bancos selecionados, remover somente os selecionados da gestão e remover todos os bancos da gestão.

Após a seleção é possível acessar abas com funcionalidades específicas, cada uma delas será abordada nos itens a seguir.

### Administração do Banco de Dados

Ao se iniciar a administração de um banco de dados, a janela deve se assemelhar à da Fig. 7.

![administração de banco de dados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/7-catalogo_de_servidores.png)

Nela é possível:

- apagar os bancos selecionados;
- atualizar versão do PostGIS: Esta ferramenta permite que bancos criados com versões antigas do PostGIS (mais antigas que a versão atualmente instalada) sejam atualizados de maneira automática; e
- criar Visões com domínios resolvidos: Permite que sejam criadas visões das tabelas dos bancos selecionados com os domínios resolvidos, ou seja, ao invés de se ver os números dos code lists da EDGV é possível ver diretamente o texto dos domínios.

### Gerenciamento de estilos

DEFINIÇÃO DE ESTILO AQUI!

A figura 8 mostra o que se obtém ao se clicar nesta aba.

![gerenciamento de estilos.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/8-catalogo_de_servidores.png)

Nesta aba é possível Importar estilos para o banco selecionado e Deletar estilos do banco selecionado.

###  Permissões

O sistema de gerenciamento de permissões do DsgTools evoluiu na versão 3.0, ficando mais amigável ao usuário. Vejamos as diferenças implementadas. A figura 9 mostra a situação inicial da aba de permissões.

![gerenciamento de permissões.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/9-catalogo_de_servidores.png)


Nos itens seguintes serão abordadas cada uma das ferramentas desta aba.

**Gerenciar usuários**

No botão gerenciar usuários é possível criar, remover e mudar senha de usuários no PostgreSQL. Ao se clicar no botão se obtém o diálogo mostrado na figura 10.

![gerenciando usuários.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/10-catalogo_de_servidores.png)

Ao se clicar em Criar Usuário se obtém o seguinte:

![criação de usuários.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/11-catalogo_de_servidores.png)

A criação de usuários é direta e simples, basta entrar com os dados solicitados e clicar em `Criar Usuário` .
Ao se clicar em `Alterar Senha` se obtém o seguinte:

![alterarando senha de usuários.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/12-catalogo_de_servidores.png)

Basta entrar com a senha nova e repetir a mesma para garantir que os dados foram entrados corretamente e clicar em Alterar Senha.

Finalizando, para se remover usuários basta selecionar pelo menos um e clicar em Remover Usuário.

**Gerenciar Perfis**

Ao se clicar em Gerenciar Perfis se obtém o seguinte:

![editando permissões.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/13-catalogo_de_servidores.png)

Neste diálogo é possível criar e apagar modelos de permissões e salvar mudanças ou reverter tudo ao estado original. Para se criar um perfil deve-se clicar em Criar Perfil e posteriormente deve-se selecionar o banco que será usado como base para a criação do modelo de permissões. Preencha o campo Nome da Propriedade com o nome desejado para o modelo de permissões. No exemplo abaixo é mostrado a criação de um modelo de permissões para hidrografia.

![modelo de permissão para hidrografia.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/14-catalogo_de_servidores.png)

Ao se confirmar a escolha é possível ver a seguinte figura onde é possível definir que partes do banco terão permissões de leitura e/ou escrita. No caso em questão se deseja que seja possível ler tudo e somente escrever na categoria hidrografia. A figura 14 mostra o resultado esperado.

![permissões de leitura total e escrita em hidrografia.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/15-catalogo_de_servidores.png)

Após terminar de editar o modelo basta clicar em Salvar mudanças no perfil para terminar a edição. Agora a permissão está disponível para ser aplicada aos usuários do banco, isso pode ser visto na figura 16.

![modelo de permissão disponível.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/16-catalogo_de_servidores.png)

Para seguir, resta aplicar o modelo de permissões criado a algum usuário, para tanto deve se clicar com o botão direito do mouse no modelo criado para ter acesso à opção `Gerenciar Permissões de Usuários` .

![gerenciando permissões de usuário.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/17-catalogo_de_servidores.png)

Ao se clicar no menu mostrado se obtém o seguinte:

![gerenciando permissões de usuário.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/18-catalogo_de_servidores.png)

Os botões centrais funcionam conforme já mencionado anteriormente. Basta selecionar os usuários aos quais se deseja atribuir o modelo de permissão selecionado e clicar em Aplicar Mudanças para concluir, como se pode ver na figura abaixo. Neste diálogo é possível atribuir e desatribuir usuários de maneira unificada.

![atribuindo permissões.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/19-catalogo_de_servidores.png)

Agora é possível ver na figura 19 que o usuário _usuario\_1_ possui a permissão para ler todo o banco real1, porém só possui permissão para escrever nas classes da categoria de hidrografia.

![permissão atribuida.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/20-catalogo_de_servidores.png)

Na janela da figura 17 é possível gerenciar permissões de usuários de maneira unificada, porém caso se deseje revogar permissões de um usuário específico é possível clicar com o botão direito nele e clicar Revogar usuário como se pode ver na figura abaixo.

![revogando usuário específico.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/21-catalogo_de_servidores.png)

**Importação/Exportação**

Esta aba também permite que modelos de permissões sejam importados e exportados, essas opções são acessadas pelos botões presentes ao lado como se pode ver na figura abaixo.

![botões de importação/exportação.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/22-catalogo_de_servidores.png)

### Cobertura Terrestre

Esta aba permite que sejam criados ajustes de cobertura terrestre que possibilitam a aquisição de feições por meio da abordagem de linha/centróide. A situação inicial desta aba pode ser vista na figura abaixo.

![ajustes de cobertura terrestre.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/23-catalogo_de_servidores.png)

**Criar ajuste**

Os ajustes de cobertura terrestre dependem da seleção de um banco de dados que será utilizado como base conforme visto na figura 13. Supondo que o nome do ajuste em questão tenha sido definido como _linha\_centroide_, se obtém o seguinte (após a seleção do banco e definição de nome de propriedade):

![criando ajuste de cobertura terrestre.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/24-catalogo_de_servidores.png)

Vamos supor que se deseja iniciar um ajuste do zero, para tanto se deve clicar em `Cancelar`, isso mostrará a seguinte janela:

![criando o ajuste.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/25-catalogo_de_servidores.png)

Agora se inicia o ajuste propriamente dito, para tanto deve se escolher a classe de moldura. Ao se escrever o nome as camadas possíveis são filtradas. Para bancos EDGV basta escrever moldura, selecionar a classe _public.aux\_moldura\_a_ e clicar em Avançar para ter acesso ao seguinte:

![classes do tipo área que compõem a cobertura terrestre.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/26-catalogo_de_servidores.png)

As classes que formam a cobertura terrestre devem ser selecionadas nesta janela com o uso dos botões presentes no meio da janela como já visto anteriormente.

![seleção de classes.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/27-catalogo_de_servidores.png)

Clicando em `Avançar` passamos para o próximo passo como se pode ver abaixo.

![seleção de linhas de cobertura terrestre.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/28-catalogo_de_servidores.png)

Da mesma forma, selecione as linhas que fecham a cobertura terrestre e clique em `Avançar` para ter acesso ao mostrado abaixo.

![terminando o ajuste de cobertura terrestre.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/29-catalogo_de_servidores.png)

Para finalizar selecione quais delimitadores de fato fecham as áreas da cobertura terrestre clicando nas caixa de seleção mostradas na figura 29. Para finalizar clique em `Terminar` para voltar.


**Apagar ajuste**

A opção de apagar ajuste permite apagar os ajustes já criados, basta selecionar os ajustes que se deseja apagar e clicar em `OK`.


**Instalar ajustes nos bancos selecionados**

Permite instalar os ajustes já criados nos bancos selecionados.


**Desinstalar ajustes nos bancos selecionados**

Permite desinstalar os ajustes já criados nos bancos selecionados.


**Manipulando ajustes de permissão nos bancos de maneira individual**

É possível remover todas os ajustes de cobertura terrestre de um dado banco com por meio do menu que aparece ao se clicar com o botão direito no banco desejado, basta clicar em Uninstall all settings from selected database e confirmar a escolha. Isto pode ser visto na figura abaixo.

![opções de cobertura terrestre para o banco selecionado.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/30-catalogo_de_servidores.png)

Ao se clicar em Manage settings from selected database é possível fazer a escolha do que se deseja instalar ou desinstalar do banco selecionado.


**Menu dos ajustes instalados**

Para se acessar o menu dos ajustes de cobertura terrestre é necessário clicar com o botão direito no ajuste instalado. O menu pode ser visto na figura a seguir.

![menu de contexto dos ajustes de cobertura instalados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/31-catalogo_de_servidores.png)

O menu contém as seguintes opções:

1. update selected setting: Permite modificar o ajuste de cobertura terrestre;
2. clone selected setting: Cria uma cópia do ajuste de cobertura terrestre. Funciona como uma criação, porém partindo de um ajuste já criado;
3. uninstall selected setting: Desinstala o ajuste do banco em que está instalado; e
4. delete selected setting: Faz o mesmo que a opção 3, porém remove o ajuste não sendo mais possível utilizá-lo.


**Importação/Exportação**

Importam ou exportam configurações da Cobertura Terrestre a partir de arquivo local (gerado pelo próprio DsgTools).

### Ajustes de Reclassificação

Aqui, ajustes de reclassificação de feições podem ser definidos, de modo que feições de uma camada sejam reclassificadas ("movidas") para outra camada de acordo com atributos já pré-estabelecidos pelo usuário. Estes ajustes são muito úteis durante a etapa de reambulação, onde o operador pode, de maneira automatizada, reclassificar feições desconhecidas com apenas um clique de um botão. Para criar um ajuste, deve-se primeiramente clicar em `Criar Ajuste` e selecionar um banco para ser usado como base. Com o banco base selecionado, surge uma caixa de diálogo conforme a Fig. 32.

![ajustes de reclassificação.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/32-catalogo_de_servidores.png)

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

![ajustes para rodovia federal.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/33-catalogo_de_servidores.png)

Seguindo em frente, podemos fazer o mesmo para rodovias estaduais para o Estado do Rio de Janeiro.

Finalizando a criação da configuração de reclassificação basta ao usuário clicar em OK. Agora o ajuste de reclassificação está disponível e pode ser visto clicando-se no botão em destaque na figura abaixo.

![acessando o ajuste de reclassificação.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/34-catalogo_de_servidores.png)


**Apagar ajuste**

A opção de apagar ajuste permite apagar os ajustes já criados, basta selecionar os ajustes que se deseja apagar e clicar em OK.


**Instalar ajustes nos bancos selecionados**

Permite instalar os ajustes já criados nos bancos selecionados.


**Desinstalar ajustes nos bancos selecionados**

Permite desinstalar os ajustes já criados nos bancos selecionados.


**Manipulando ajustes de reclassificação nos bancos de maneira individual**

É possível remover todos os ajustes de reclassifição de um dado banco por meio do menu que aparece ao se clicar com o botão direito no banco desejado, basta clicar em `Uninstall all settings from selected database` e confirmar a escolha. Isto pode ser visto na figura abaixo.

![opções de reclassificação de feições para o banco selecionado.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/35-catalogo_de_servidores.png)

Ao se clicar em `Manage settings from selected database` é possível fazer a escolha do que se deseja instalar ou desinstalar do banco selecionado.


**Menu dos ajustes instalados**

Para se acessar o menu dos ajustes de reclassificação de feições é necessário clicar com o botão direito no ajuste instalado. O menu pode ser visto na figura a seguir.

![menu de contexto dos ajustes de cobertura instalados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/2-catalogo_de_servidores/36-catalogo_de_servidores.png)

O menu contém as seguintes opções:

1. `Update selected setting`: permite modificar o ajuste de cobertura terrestre;
2. `Clone selected setting`: cria uma cópia do ajuste de cobertura terrestre. Funciona como uma criação, porém partindo de um ajuste já criado;
3. `Uninstall selected setting on all selected databases`: desinstala o ajuste dos bancos selecionados; e
4. `Delete selected setting`: faz o mesmo que a opção 3, porém remove o ajuste não sendo mais possível utilizá-lo.

**Importação/Exportação**

Importam ou exportam configurações de reclassificação a partir de arquivo local (gerado pelo próprio DsgTools).