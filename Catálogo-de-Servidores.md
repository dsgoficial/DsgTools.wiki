Abaixo podem ser acessadas as informações acerca das ferramentas de servidores existentes no DsgTools

![Cat. Servidores](https://github.com/jpesperidiao/PFC16/blob/master/imagens/1-catalogo_de_servidores.png)


## Confirgurar Servidor

Aqui é possível ver um vídeo mostrando como realizar a configuração de servidores. Para maiores detalhes conceituais existem, abaixo do vídeo, os conceitos relacionados.

[![Configurar Sevidor 1](http://img.youtube.com/vi/7jUluKrOz44/0.jpg)](http://www.youtube.com/watch?v=7jUluKrOz44)

Para se iniciar o uso do plugin os servidores de banco de dados devem ser catalogados. Esse catálogo é feito no menu:

Ferramentas DSG – Catálogo de Servidores – Visualizar Servidor

A janela a seguir é onde são listados os servidores configurados. É possivel se adicionar uma nova conexão ( `Adiciona` ), remover ( `Remover` ), editar ( `Edita` ) e testar ( `Testa` )

![2 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/2-catalogo_de_servidores.png)

A janela a seguir é aberta quando se clica em `Adiciona` ou `Edita` . Deve-se preencher um nome para a identificação do servidor (a critério do usuário), o endereço do servidor (endereço IP ou localhost em caso de servido local), a porta de acesso, além de usuário e senha de acesso.

![3 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/3-catalogo_de_servidores.png)

Quando configurado, o servidor aparecerá na lista de servidores conforme a imagem a seguir. Após a configuração, é possível testar a conexão clicando-se em Testa.

![4 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/4-catalogo_de_servidores.png)

## Gerenciar DBs de Servidor

Um administrador de bancos de dados pode desejar gerenciar bancos de dados criados ou não pelo DsgTools. A figura 5 mostra o estado inicial da ferramenta.

![5 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/5-catalogo_de_servidores.png)

O primeiro passo para iniciar o gerenciamento é selecionar um servidor. Após isso deve-se selecionar os bancos que serão gerenciados, múltiplos bancos podem ser selecionados (Para facilitar este manual, apenas um banco será usado).

Após selecionar um servidor deve ser selecionado uma versão de banco de dados. O DSTools permite trabalhar com bancos ET-EDGV 2.1.3, ET-EDGV Fter 2ª Edição e bancos não ET-EDGV. A partir da versão 3.0 o DSGTools permite acesso a qualquer banco PostGIS, tornando o DSGTools uma ferramenta genérica no que diz respeito a bancos PostGIS. A figura mostra o caso da seleção de bancos EDGV 2.1.3.

![6 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-catalogo_de_servidores.png)

Os botões em destaque no meio do diálogo acima permitem respectivamente, gerenciar tudo, gerenciar somente os bancos selecionados, remover somente os selecionados da gestão, remover todos os bancos da gestão.

Após a seleção é possível acessar abas com funcionalidades específicas, cada uma delas será abordada nos itens a seguir.

### Administração do Banco de Dados

A figura 7 mostra o que se obtem ao se entrar nesta aba.

![7 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/7-catalogo_de_servidores.png)

Nela é possível:
+ Apagar os bancos selecionados
+ Atualizar versão do PostGIS: Esta ferramenta permite que bancos criados com versões antigas do PostGIS (menores que a versão atualmente instalada) sejam atualizados de maneira automática.
+ Criar Visões com domínios resolvidos: Permite que sejam criadas visões das tabelas dos bancos selecionados com os domínios resolvidos, ou seja, ao invés de se ver os números dos code lists da EDGV é possível ver diretamente o texto dos domínios.

### Gerenciamento de estilos

A figura 8 mostra o que se obtem ao se clicar nesta aba.

![8 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/8-catalogo_de_servidores.png)

Nesta aba é possível Importar estilos para o banco selecionado e Deletar estilos do banco selecionado.

###  Permissões

O sistema de gerenciamento de permissões do DSGTools evoluiu na versão 3.0, ficando mais amigável ao usuário. Vejamos as diferenças implementadas. A figura 9 mostra a situação inicial da aba de permissões.

![9 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/9-catalogo_de_servidores.png)


Nos itens seguintes serão abordadas cada uma das ferramentas desta aba.

**Gerenciar usuários**

No botão gerenciar usuários é possível criar, remover e mudar senha de usuários no PostgreSQL. Ao se clicar no botão se obtém o diálogo mostrado na figura 10.

![10 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/10-catalogo_de_servidores.png)

Ao se clicar em Criar Usuário se obtém o seguinte:

![11 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/11-catalogo_de_servidores.png)

A criação de usuários é direta e simples, basta entrar com os dados solicitados e clicar em Criar Usuário.
Ao se clicar em Alterar Senha se obtém o seguinte:

![12 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/12-catalogo_de_servidores.png)

Basta entrar com a senha nova e repetir a mesma para garantir que os dados foram entrados corretamente e clicar em Alterar Senha.

Finalizando, para se remover usuários basta selecionar pelo menos um e clicar em Remover Usuário.

**Gerenciar Perfis**

Ao se clicar em Gerenciar Perfis se obtém o seguinte:

![13 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/13-catalogo_de_servidores.png)

Neste diálogo é possível criar e apagar modelos de permissões e salvar mudanças ou reverter tudo ao estado original. Para se criar um perfil deve-se clicar em Criar Perfil e posteriormente deve-se selecionar o banco que será usado como base para a criação do modelo de permissões. Preencha o campo Nome da Propriedade com o nome desejado para o modelo de permissões. No exemplo abaixo é mostrado a criação de um modelo de permissões para hidrografia.

![14 Cat. Serv.](https://github.com/jpesperidiao/PFC16/blob/master/imagens/14-catalogo_de_servidores.png)