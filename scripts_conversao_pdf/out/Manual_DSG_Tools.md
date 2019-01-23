
# Ferramentas de Servidor
Conjunto de ferramentas disponibilizadas para a gestão de bancos de dados geoespaciais.

## Configurar servidores

Aqui é possível ver um vídeo mostrando como realizar a configuração de servidores. Para maiores detalhes conceituais existem, abaixo do vídeo, os conceitos relacionados.

[![Configurar Sevidor 1](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/youtube/7jUluKrOz44.jpg)](http://www.youtube.com/watch?v=7jUluKrOz44)

Para se iniciar o uso do plugin os servidores de banco de dados devem ser catalogados. Este catálogo é feito no menu:

`DSGTools` > `Ferramentas de Servidor` > `Configurar servidores`

A janela a seguir é onde são listados os servidores configurados. É possivel adicionar ( `Adicionar` ), remover ( `Remover` ), editar ( `Editar` ) e testar ( `Testar` ) uma se a conexão está acessível.

![janela de configuração de bancos de dados.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/2-catalogo_de_servidores.png)

A janela a seguir é aberta quando se clica em `Adicionar` ou `Editar` . Deve-se preencher um nome para a identificação do servidor (a critério do usuário), o endereço do servidor (endereço IP ou localhost em caso de servido local), a porta de acesso, além de usuário e senha de acesso.

![adicionando uma conexão com servidor.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/3-catalogo_de_servidores.png)

Quando configurado, o servidor aparecerá na lista de servidores conforme a imagem a seguir. Após a configuração, é possível testar a conexão clicando-se em `Testar` .

![conexão com servidor criado.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/4-catalogo_de_servidores.png)

## Gerenciar bancos de dados de um servidor

Por meio desta ferramenta, um administrador de bancos de dados pode gerir bancos de dados criados _ou não_ pelo DsgTools, clicando em `DSGTools` > `Catálogo de Servidores` > `Gerenciar bancos de dados de um servidor` . A figura 5 mostra o estado inicial da ferramenta.

![ferramenta de gestão de bancos de dados.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/5-catalogo_de_servidores.png)

O primeiro passo para iniciar o gerenciamento é selecionar um servidor. Após isso deve-se selecionar os bancos que serão gerenciados (múltiplos bancos podem ser selecionados simultaneamente).

Após selecionar um servidor, deve ser escolhida uma versão de banco de dados. O DSGTools permite trabalhar com bancos ET-EDGV 2.1.3, ET-EDGV Fter 2ª Edição e bancos não ET-EDGV. Desde a versão 3.0 o DSGTools permite acesso a qualquer banco PostGIS, tornando o DsgTools uma ferramenta genérica no que diz respeito a bancos PostGIS. A figura mostra o caso da seleção de bancos EDGV 2.1.3.

![seleção de bancos EDGV 2.1.3.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/6-catalogo_de_servidores.png)

Os botões em destaque no meio do diálogo acima permitem, respectivamente, gerenciar tudo, gerenciar somente os bancos selecionados, remover somente os selecionados da gestão e remover todos os bancos da gestão.

Após a seleção é possível acessar abas com funcionalidades específicas, cada uma delas será abordada nos itens a seguir.

### Administração do Banco de Dados

Ao se iniciar a administração de um banco de dados, a janela deve se assemelhar à da Fig. 7.

![administração de banco de dados.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/7-catalogo_de_servidores.png)

Nela é possível:

- apagar os bancos selecionados;
- atualizar versão do PostGIS: Esta ferramenta permite que bancos criados com versões antigas do PostGIS (mais antigas que a versão atualmente instalada) sejam atualizados de maneira automática; e
- criar Visões com domínios resolvidos: Permite que sejam criadas visões das tabelas dos bancos selecionados com os domínios resolvidos, ou seja, ao invés de se ver os números dos code lists da EDGV é possível ver diretamente o texto dos domínios.

### Gerenciamento de estilos

A figura 8 mostra o que se obtém ao se clicar nesta aba.

![gerenciamento de estilos.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/8-catalogo_de_servidores.png)

Nesta aba é possível `Importar estilos` para o banco selecionado e `Deletar estilo`s do banco selecionado.

###  Permissões

O sistema de gerenciamento de permissões do DsgTools evoluiu na versão 3.0, ficando mais amigável ao usuário. Vejamos as diferenças implementadas. A figura 9 mostra a situação inicial da aba de permissões.

![gerenciamento de permissões.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/9-catalogo_de_servidores.png)


Nos itens seguintes serão abordadas cada uma das ferramentas desta aba.

**Gerenciar usuários**

No botão `Gerenciar usuários` é possível criar, remover e mudar senha de usuários no PostgreSQL. Ao se clicar no botão se obtém o diálogo mostrado na figura 10.

![gerenciando usuários.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/10-catalogo_de_servidores.png)

Ao se clicar em `Criar Usuário` se obtém o seguinte:

![criação de usuários.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/11-catalogo_de_servidores.png)

A criação de usuários é direta e simples, basta entrar com os dados solicitados e clicar em `Criar Usuário`.
Ao se clicar em `Alterar Senha` se obtém o seguinte:

![alterarando senha de usuários.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/12-catalogo_de_servidores.png)

Basta entrar com a senha nova e repetir a mesma para garantir que os dados foram entrados corretamente e clicar em `Alterar Senha`.

Finalizando, para se remover usuários basta selecionar pelo menos um e clicar em `Remover Usuário`.

**Gerenciar Perfis**

Ao se clicar em Gerenciar Perfis se obtém o seguinte:

![editando permissões.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/13-catalogo_de_servidores.png)

Neste diálogo é possível criar e apagar modelos de permissões e salvar mudanças ou reverter tudo ao estado original. Para se criar um perfil deve-se clicar em `Criar Perfil` e posteriormente deve-se selecionar o banco que será usado como base para a criação do modelo de permissões. Preencha o campo `Nome da Propriedade` com o nome desejado para o modelo de permissões. No exemplo abaixo é mostrado a criação de um modelo de permissões para hidrografia.

![modelo de permissão para hidrografia.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/14-catalogo_de_servidores.png)

Ao se confirmar a escolha é possível ver a seguinte figura onde é possível definir que partes do banco terão permissões de leitura e/ou escrita. No caso em questão se deseja que seja possível ler tudo e somente escrever na categoria hidrografia. A figura 14 mostra o resultado esperado.

![permissões de leitura total e escrita em hidrografia.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/15-catalogo_de_servidores.png)

Após terminar de editar o modelo basta clicar em `Salvar mudanças no perfil` para terminar a edição. Agora a permissão está disponível para ser aplicada aos usuários do banco, isso pode ser visto na figura 16.

![modelo de permissão disponível.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/16-catalogo_de_servidores.png)

Para seguir, resta aplicar o modelo de permissões criado a algum usuário, para tanto deve se clicar com o botão direito do mouse no modelo criado para ter acesso à opção `Gerenciar Permissões de Usuários` .

![gerenciando permissões de usuário.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/17-catalogo_de_servidores.png)

Ao se clicar no menu mostrado se obtém o seguinte:

![gerenciando permissões de usuário.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/18-catalogo_de_servidores.png)

Os botões centrais funcionam conforme já mencionado anteriormente. Basta selecionar os usuários aos quais se deseja atribuir o modelo de permissão selecionado e clicar em `Aplicar Mudanças` para concluir, como se pode ver na figura abaixo. Neste diálogo é possível atribuir e desatribuir usuários de maneira unificada.

![atribuindo permissões.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/19-catalogo_de_servidores.png)

Agora é possível ver na figura 19 que o usuário _usuario\_1_ possui a permissão para ler todo o banco real1, porém só possui permissão para escrever nas classes da categoria de hidrografia.

![permissão atribuida.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/20-catalogo_de_servidores.png)

Na janela da figura 17 é possível gerenciar permissões de usuários de maneira unificada, porém caso se deseje revogar permissões de um usuário específico é possível clicar com o botão direito nele e clicar `Revogar usuário` como se pode ver na figura abaixo.

![revogando usuário específico.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/21-catalogo_de_servidores.png)

**Importação/Exportação**

Esta aba também permite que modelos de permissões sejam importados e exportados, essas opções são acessadas pelos botões presentes ao lado como se pode ver na figura abaixo.

![botões de importação/exportação.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/22-catalogo_de_servidores.png)

### Cobertura Terrestre

Esta aba permite que sejam criados ajustes de cobertura terrestre que possibilitam a aquisição de feições por meio da abordagem de linha/centróide. A situação inicial desta aba pode ser vista na figura abaixo.

![ajustes de cobertura terrestre.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/23-catalogo_de_servidores.png)

**Criar ajuste**

Os ajustes de cobertura terrestre dependem da seleção de um banco de dados que será utilizado como base conforme visto na figura 13. Supondo que o nome do ajuste em questão tenha sido definido como _linha\_centroide_, se obtém o seguinte (após a seleção do banco e definição de nome de propriedade):

![criando ajuste de cobertura terrestre.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/24-catalogo_de_servidores.png)

Vamos supor que se deseja iniciar um ajuste do zero, para tanto se deve clicar em `Cancelar`, isso mostrará a seguinte janela:

![criando o ajuste.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/25-catalogo_de_servidores.png)

Para iniciar o ajuste, deve-se escolher a classe de moldura. Ao se escrever o nome as camadas possíveis são filtradas. Para bancos EDGV basta escrever moldura, selecionar a classe _public.aux\_moldura\_a_ e clicar em `Avançar` para ter acesso ao seguinte:

![classes do tipo área que compõem a cobertura terrestre.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/26-catalogo_de_servidores.png)

As classes que formam a cobertura terrestre devem ser selecionadas nesta janela com o uso dos botões presentes no meio da janela como já visto anteriormente.

![seleção de classes.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/27-catalogo_de_servidores.png)

Clicando em `Avançar` passamos para o próximo passo como se pode ver abaixo.

![seleção de linhas de cobertura terrestre.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/28-catalogo_de_servidores.png)

Da mesma forma, selecione as linhas que fecham a cobertura terrestre e clique em `Avançar` para ter acesso ao mostrado abaixo.

![terminando o ajuste de cobertura terrestre.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/29-catalogo_de_servidores.png)

Para finalizar selecione quais delimitadores de fato fecham as áreas da cobertura terrestre clicando nas caixa de seleção mostradas na figura 29. Para finalizar clique em `Terminar` para voltar.


**Apagar ajuste**

A opção de apagar ajuste permite apagar os ajustes já criados, basta selecionar os ajustes que se deseja apagar e clicar em `OK`.


**Instalar ajustes nos bancos selecionados**

Permite instalar os ajustes já criados nos bancos selecionados.


**Desinstalar ajustes nos bancos selecionados**

Permite desinstalar os ajustes já criados nos bancos selecionados.


**Manipulando ajustes de permissão nos bancos de maneira individual**

É possível remover todas os ajustes de cobertura terrestre de um dado banco com por meio do menu que aparece ao se clicar com o botão direito no banco desejado, basta clicar em Uninstall all settings from selected database e confirmar a escolha. Isto pode ser visto na figura abaixo.

![opções de cobertura terrestre para o banco selecionado.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/30-catalogo_de_servidores.png)

Ao se clicar em `Manage settings from selected database` é possível fazer a escolha do que se deseja instalar ou desinstalar do banco selecionado.


**Menu dos ajustes instalados**

Para se acessar o menu dos ajustes de cobertura terrestre é necessário clicar com o botão direito no ajuste instalado. O menu pode ser visto na figura a seguir.

![menu de contexto dos ajustes de cobertura instalados.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/31-catalogo_de_servidores.png)

O menu contém as seguintes opções:

1. `update selected setting`: Permite modificar o ajuste de cobertura terrestre;
2. `clone selected setting`: Cria uma cópia do ajuste de cobertura terrestre. Funciona como uma criação, porém partindo de um ajuste já criado;
3. `uninstall selected setting`: Desinstala o ajuste do banco em que está instalado; e
4. `delete selected setting`: Faz o mesmo que a opção 3, porém remove o ajuste não sendo mais possível utilizá-lo.


**Importação/Exportação**

Importam ou exportam configurações da Cobertura Terrestre a partir de arquivo local (gerado pelo próprio DsgTools).

### Ajustes de Reclassificação

Aqui, ajustes de reclassificação de feições podem ser definidos, de modo que feições de uma camada sejam reclassificadas ("movidas") para outra camada de acordo com atributos já pré-estabelecidos pelo usuário. Estes ajustes são muito úteis durante a etapa de reambulação, onde o operador pode, de maneira automatizada, reclassificar feições desconhecidas com apenas um clique de um botão. Para criar um ajuste, deve-se primeiramente clicar em `Criar Ajuste` e selecionar um banco para ser usado como base. Com o banco base selecionado, surge uma caixa de diálogo conforme a Fig. 32.

![ajustes de reclassificação.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/32-catalogo_de_servidores.png)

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

![ajustes para rodovia federal.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/33-catalogo_de_servidores.png)

Seguindo em frente, podemos fazer o mesmo para rodovias estaduais para o Estado do Rio de Janeiro.

Finalizando a criação da configuração de reclassificação basta ao usuário clicar em OK. Agora o ajuste de reclassificação está disponível e pode ser visto clicando-se no botão em destaque na figura abaixo.

![acessando o ajuste de reclassificação.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/34-catalogo_de_servidores.png)


**Apagar ajuste**

A opção de apagar ajuste permite apagar os ajustes já criados, basta selecionar os ajustes que se deseja apagar e clicar em OK.


**Instalar ajustes nos bancos selecionados**

Permite instalar os ajustes já criados nos bancos selecionados.


**Desinstalar ajustes nos bancos selecionados**

Permite desinstalar os ajustes já criados nos bancos selecionados.


**Manipulando ajustes de reclassificação nos bancos de maneira individual**

É possível remover todos os ajustes de reclassifição de um dado banco por meio do menu que aparece ao se clicar com o botão direito no banco desejado, basta clicar em `Uninstall all settings from selected database` e confirmar a escolha. Isto pode ser visto na figura abaixo.

![opções de reclassificação de feições para o banco selecionado.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/35-catalogo_de_servidores.png)

Ao se clicar em `Manage settings from selected database` é possível fazer a escolha do que se deseja instalar ou desinstalar do banco selecionado.


**Menu dos ajustes instalados**

Para se acessar o menu dos ajustes de reclassificação de feições é necessário clicar com o botão direito no ajuste instalado. O menu pode ser visto na figura a seguir.

![menu de contexto dos ajustes de cobertura instalados.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/2-catalogo_de_servidores/36-catalogo_de_servidores.png)

O menu contém as seguintes opções:

1. `Update selected setting`: permite modificar o ajuste de cobertura terrestre;
2. `Clone selected setting`: cria uma cópia do ajuste de cobertura terrestre. Funciona como uma criação, porém partindo de um ajuste já criado;
3. `Uninstall selected setting on all selected databases`: desinstala o ajuste dos bancos selecionados; e
4. `Delete selected setting`: faz o mesmo que a opção 3, porém remove o ajuste não sendo mais possível utilizá-lo.

**Importação/Exportação**

Importam ou exportam configurações de reclassificação a partir de arquivo local (gerado pelo próprio DsgTools).

\pagebreak[1]

# DSGTools: Provedor de Algoritmos
Os processos de validação do DSGTools são disponibilizados por meio da estrutra da ferramenta _`Processing`_, do próprio QGIS, por meio da criação de um provedor de algoritmos do DSGToools, tal qual o do GRASS, por exemplo.

A estrutura de provedor de algoritmos permite a criação de modelos pelo `Modelador em processamento` da `Caixa de Ferramentas de processamento` do QGIS, de modo a criar encadeamentos entre os próprios algoritmos do DSGTools, além de todos os outros disponibilizados pelo QGIS.

Os algoritmos foram classificados em 7 (sete) categorias:

Classificação | Descrição
----|------------------------
Geométricos   | desc
Correção      | desc
Identificação | desc
Manipuçação   | desc
De Rede       | desc
Toplógicos    | desc
Outros        | desc

## Processos geométricos

### Separar buraco do exterior de um polígono

Processo que separa o buraco da feição ("rosquinha"), apresentando duas feições como resultado: uma que representa o buraco que havia e outra que representa a feição original com o buraco preenchido.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de polígonos de entrada | Camada vetorial | Não | Camada a ser processada em busca de feições do tipo "rosquinha" de primitiva tipo polígono.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Camada externa | Camada vetorial | Não | Camada na qual serão exibidas as feições representativas da parte externa das feições com buraco.
Buraco | Camada vetorial | Não | Camada na qual serão exibidas as feições representativas da parte interna (buraco) das feições com buraco.

## Processos de correção

### Remover feições duplicadas

Processo que identifica e remove feições com um mesmo conjunto de atributos e geometrias iguais.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de feições duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições.

### Remover geometrias duplicadas

Processo que identifica e remove feições com geometrias iguais (não considera o conjunto de atributos das feições).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de geometrias duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Remover linhas pequenas

Processo que identifica e remove feições de primitiva do tipo linha com comprimentos menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de linhas pequenas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de comprimento de linha | Real | Não | Indica o comprimento mínimo que uma linha pode ter para que não seja considerada pequena.

### Remover polígonos pequenos

Processo que identifica e remove feições de primitiva do tipo polígono com áreas menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de polígonos pequenos.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de área | Real | Não | Indica a área mínima que um polígono pode ter para que não seja considerado pequeno.

## Processos de Identificação

### Identificar ângulos fora de limites

Identifica feições (polígonos ou linhas) que possuem vértices consecutivos que formam ângulos menores que um limite pré-estabelecido (tolerância).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de ângulos pequenos.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Ângulo mínimo | Real | Não | Indica o ângulo mínimo que pode ser formado por vértices consecutivos de uma feição para que não seja considerado inválido.

Abaixo, pode-se ver a entrada do valor de 10° como limite.

![parâmetros do processo.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/6-ferramenta_de_producao/producao20.png)

Considere que a feição analisada será a da próxima figura.

![feição a ser analisada.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/6-ferramenta_de_producao/producao21.png)

Quando finalizado, o processo levantará _flags_ para posterior intervenção do operador, marcando os vértices mostrados na figura abaixo.

![_flags_ indicadas pelo processo `Identificar ângulos fora de limites`.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/6-ferramenta_de_producao/producao22.png)

### Identificar ângulos fora de limites na cobertura terrestre

Identifica feições (polígonos ou linhas) que possuem vértices consecutivos que formam ângulos menores que um limite pré-estabelecido (tolerância) na cobertura terrestre (CT). Neste processo, uma lista de camadas que compõem a CT é unificada, de modo a se comportarem como uma única camada (a camada de cobertura terrestre).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Lista de camadas vetoriais | Não | Camadas componentes da CT a serem processadas em busca de ângulos pequenos.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Ângulo mínimo | Real | Não | Indica o ângulo mínimo que pode ser formado por vértices consecutivos de uma feição para que não seja considerado inválido.

### Identificar buracos e sobreposições na camada de cobertura terrestre

Identifica feições (polígonos ou linhas) que possuem buracos ou sobreposições entre elas. Neste processo, uma lista de camadas que compõem a CT é unificada, de modo a se comportarem como uma única camada (a camada de cobertura terrestre).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camadas do tipo polígono da CT | Lista de camadas vetoriais | Não | Camadas componentes da CT de primitiva polígono a serem processadas em busca de buracos e sobreposições.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Camada de referência | Camada vetorial | Sim | Camada de limites da região a ser analisada.

### Identificar buracos na camada

Identifica feições de camadas do tipo polígono que possuem buracos em sua composição.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de polígono de entrada | Camada vetorial | Não | Camada a ser processada em busca de buracos em suas feições.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Identificar e consertar geometrias inválidas

Identifica feições que possuem geometrias inválidas: auto-interseção, geometria vazia, nó sobreposto/duplicado, etc.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de geometrias inválidas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Consertar geometrias da camada de entrada | Booleano | Não | Indica se o algoritmo deve ser executado em modo de correção ou se deve apenas indicar as geometrias inválidas presentes.

### Identificar feições duplicadas

Processo que identifica feições com um mesmo conjunto de atributos e geometrias iguais.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de feições duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições.

### Identificar geometrias duplicadas

Processo que identifica feições com geometrias iguais (não considera o conjunto de atributos das feições).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de geometrias duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Identificar geometrias duplicadas

Processo que identifica feições com geometrias iguais (não considera o conjunto de atributos das feições).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de geometrias duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Identificar linhas duplicadas na cobertura terrestre

VAI SER RENOMEADO

### Identificar linhas pequenas

Processo que identifica feições de primitiva do tipo linha com comprimentos menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de linhas pequenas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de comprimento de linha | Real | Não | Indica o comprimento mínimo que uma linha pode ter para que não seja considerada pequena.

### Identificar polígonos duplicados na cobertura terrestre

VAI SER RENOMEADO

### Identificar polígonos pequenos

Processo que identifica feições de primitiva do tipo polígono com áreas menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de polígonos pequenos.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de área | Real | Não | Indica a área mínima que um polígono pode ter para que não seja considerado pequeno.

### Identificar pontas soltas

Processo que identifica feições de primitiva do tipo linha que estão a uma distância menor de outra feição à qual devesse ser atraída/estar conectada.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de linhas desconectadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Raio de busca | Real | Não | Distância mínima de uma feição a outra (de uma camada que devesse ser atraí-la) para que não seja considerada desconectada (ponta solta).
Camada de filtro do tipo linha | Lista de camadas vetoriais | Sim | Camadas do tipo linhas a serem adicionadas à regra de checagem de proximidade quando for buscar feições próximas à analisada.
Camada de filtro do tipo polígono | Lista de camadas vetoriais | Sim | Camadas do tipo polígono a serem adicionadas à regra de checagem de proximidade quando for buscar feições próximas à analisada.
Ignorar pontas soltas em linhas não segmentadas | Booleano | Não | .
Ignorar raio de busca na própria camada | Booleano | Não | Indica se o algoritmo deve considerar que as linhas de uma mesma camada devem SEMPRE se tocar.

### Identificar pontos duplicados na cobertura terrestre

VAI SER RENOMEADO

### Identificar sobreposições

Identifica feições de camadas do tipo polígono que se sobrepõem a outras.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de polígonos de entrada | Camada vetorial | Não | Camada a ser processada em busca de sobreposições entre suas feições.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

## Processos de Manipulação

### Colar ao grid e atualizar camada

<DESCRICAO!>

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser processada .
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância | Real | Não | .

### Colar camada em camada

Atrai feições de uma camada a outra, de referência, quando a distância entre elas é menor ou igual ao raio de atração.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser colada à referência.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Camada de referência | Camada vetorial | Não | Camada a ser utilizada como referência para o deslocamento das feições da camada de entrada.
Raio de atração (_snap_) | Real | Não | Distância máxima para que uma feição da camada de entrada seja atraída à referência.
Comportamento | Lista de opções | Não | Modos sob os quais as operações de _snap_ serão executas.

<ADICIONAR UM QUADRO PARA EXPLICAR OS MODOS!>

### Cortar feições com áreas

Cortar feições de uma camada que possuem interseção (sobreposição) com outra, da camada de referência. Desta operação, surgem duas partes (interna e externa à feição de referência) e, assim, o usuário tem as opções de manter as partes internas, externas ou ambas (porém seccionadas) das feições que foram cortadas.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser cortada.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Camada de referência | Camada vetorial | Não | Camada a ser utilizada como referência para o corte das feições da camada de entrada.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de referência.
Comportamento | Lista de opções | Não | Opções de quais partes dos cortes devem ser mantidos.

### Desagregar geometrias

Separa as partes de feições com multi-partes em diversas partes simples.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ter a geometria de suas feições desagregada.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Dissolve polígonos com mesmo conjunto de atributos

Une polígonos adjacentes que compartilham um mesmo conjunto de atributos.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser dissolvida.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Área max. a ser dissolvida | Real | Sim | Área máxima para que uma feição possa ser dissolvida a outra adjacente.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições.

### Limpar geometrias

Algoritmo que utiliza o GRASS. Executa operações de _snap_, remoção de pontas soltas, quebra de linhas/limites em interseções de geometrias (remoção de _loop_ colapsado, por exemplo), remoção de ângulos pequenos (precisão do GRASS) e _snaps_.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Camada de entrada | Camada vetorial | Não | Camada a ser dissolvida.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Raio de atração (_snap_) | Real | Não | Área máxima para que uma feição possa ser dissolvida a outra adjacente.
Área mínima | Real | Não | Área máxima para que uma feição possa ser dissolvida a outra adjacente.

Resumindo, problemas como os presentes na figura a seguir são resolvidos automaticamente gerando os resultados presentes na figura posterior.

![feições que apresentam inconsistências.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/6-ferramenta_de_producao/producao23.png)

![feições da figura anterior após a aplicação do processo `Limpar geometrias`.](/home/esperidiao/Documents/projetos/manual_dsg_tools/DsgTools.wiki/scripts_conversao_pdf/../imagens/6-ferramenta_de_producao/producao23_resultados.png)


\pagebreak[1]
