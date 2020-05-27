[INCOMPLETO]
## Alterações da versão 4.1

Entre uma série de mudanças de versões do QGIS, o DSGTools se modernizou e acompanhou as atualizações do _software_ por meio de correções de _bugs_, melhorias de desempenho e experiência de usuário além de algumas novas ferramentas.

O DSGTools 4.1 é desenvolvido para a versão LTR atual do QGIS, a QGIS 3.10.6 - A Coruña, embora funcione com outras versões do QGIS.

## Lançamentos 

### Ferramentas de Produção

#### Caixa de Ferramentas de Validação

A antiga `Caixa de Ferramentas de Validação` foi redesenhada para melhor se adequar às formas de distribuição dos algoritmos do DSGTools e às demandas de Gestão da Diretoria de Serviço Geográfico do Exército Brasileiro (DSG).

Funcionalidades agregadas por esta ferramenta:

- execução de encadeamentos de _models_ do QGIS com controle de execução em caso de _flags_;
- fácil distribuição de rotinas de validação por meio de `Workflows` (um único arquivo exportável da caixa de ferramenta que engloba os modelos);
- versionamento dos fluxos e controle de distribuição dos `workflows`.

![gif de exemplo de funcionamento]()

![exemplo de `Workflow` executado]()

Conforme o funcionamento da própria estrutura de processamento do QGIS, os algoritmos (salvo situações de exceção) são executados em _threads_ secundárias, o que significa que a interface do QGIS não irá travar durante a execução dos algoritmos. Isto exige, porém, cuidado para não se editar editar feições/camadas que estejam sendo processadas em segundo plano.

#### Caixa de Ferramentas de Classificação

Também redesenhada, a `Caixa de Ferramentas de Classificação` agora pode ser usada genericamente para quaisquer camadas vetoriais suportadas e carregadas no QGIS. Caso a camada possua mapa de valor atribuído a seus atributos, estes serão refletidos pelas interfaces da ferramenta.

![gif de exemplo de funcionamento]()

### Provedor de Algoritmos do DSGTools no QGIS

Além da manutenção de algoritmos já existentes, foram adicionados alguns outros, conforme apresentados a seguir.

Obs.: o algoritmo `Identify Contour Line Out of Threshold` foi removido, uma vez que será englobado por outro processo, o `Identify Terrain Model Errors (Identificar erros de modelagem do terreno)`.

#### Algoritmos de validação

**1. Build polygons from center points and boundaries**

Nome traduzido proposto: `Construir polígonos a partir de limites e centroides`

Algoritmo criado para que se possam gerar polígonos a partir de camadas do tipo linha que definam os limites de cada polígono e centroides, que possuem seus atributos. Ao se reconstruir os polígonos a partir dos limites, associa-se espacialmente os centroides dentro de cada polígono gerado para, então, definir os atributos do novo polígono.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Tolerância de comprimento de linha | Real | Não | < DESCRIÇÃO DO PARÂMETRO >.

**2. Enforce spatial rules**

Nome traduzido proposto: `Aplicar regras espaciais`

Este algoritmo provê uma interface de modo que o usuário consiga verificar se uma coleção de camadas respeita um conjunto de regras espaciais (e.g. feições Camada A intersecta 1 ou mais feições da Camada B). Neste algoritmo, pode-se verificar, por exemplo, se as camadas de um banco ET-EDGV seguem as regras de relacionamento espacial proposta pela ET-ADGV.

![gif de exemplo de funcionamento]()

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Tolerância de comprimento de linha | Real | Não | < DESCRIÇÃO DO PARÂMETRO >.

**3. Identify unshared vertex on intersections**

Nome traduzido proposto: `Identificar vértice não compartilhado em interseções`

Este algoritmo considera que as interseções entre feições de duas camadas exigem a presença de um vértice para cada uma delas. Assim, identifica como _flag_ as interseções entre duas feições que não possuem um vértice compartilhado por ambas as feições.

![gif de exemplo de funcionamento]()

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Tolerância de comprimento de linha | Real | Não | < DESCRIÇÃO DO PARÂMETRO >.

**4. Identify unshared vertex on shared edges**

Nome traduzido proposto: `Identificar vértice não compartilhado em arestas`

Similarmente ao `Identify unshared vertex on intersections`, identifica que para feições que compartilhem uma aresta devem, obrigatoriamente, compartilhar os vértices. _Flags_ são apontadas nos vértices de arestas compartilhadas que não pertençam a todas as feições que compartilhem esta aresta.

![gif de exemplo de funcionamento]()

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Tolerância de comprimento de linha | Real | Não | < DESCRIÇÃO DO PARÂMETRO >.

**5. Identify vertex near edges**

Nome traduzido proposto: `Identificar vértices próximos a arestas`

Algoritmo que busca identificar vértices de um mesmo polígono que estejam próximo a uma aresta do próprio polígono. Assim, situações em que o polígono "afina" demais são detectadas, por exemplo.

![gif de exemplo de funcionamento]()

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Tolerância de comprimento de linha | Real | Não | < DESCRIÇÃO DO PARÂMETRO >.

**6. Douglas Peucker simplification for lines**

Nome traduzido proposto: `Simplificação de Douglas Peucker para linhas`

Aplicação do algoritmo de simplificação de geometrias de Douglas Peucker para camadas do tipo linha.

![gif de exemplo de funcionamento]()

**7. Unbuild polygons**

Nome traduzido proposto: `Identificar vértices próximos a arestas`

Este algoritmo desconstrói polígonos, transformando-o em um conjunto de linhas, equivalentes aos seus limites, e tem seus atributos expostos em uma camada de pontos (centorides). Assim, é o equivalente a uma "operação inversa" do que executa o algoritmo `Build polygons from center points and boundaries`.

![gif de exemplo de funcionamento]()

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Tolerância de comprimento de linha | Real | Não | < DESCRIÇÃO DO PARÂMETRO >.

#### Outros algoritmos

**1. Create frames with constraints**

Nome traduzido proposto: `Criar molduras a partir de geometrias`.

Para uma dada camada de feições vetoriais, são geradas molduras em toda a extensão da camada, de modo que todas as partes de todas as feições tenham a moldura de sua região criada.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Tolerância de comprimento de linha | Real | Não | < DESCRIÇÃO DO PARÂMETRO >.

**2. Multiple output unit test**

Nome traduzido proposto: `Testes de unidade de algoritmos de saída múltipla`.

Executa uma série de testes programados e compara saídas com dados de controle de modo a verificar o correto funcionamento de algoritmos com mais de uma camada de saída.

Algoritmo desenvolvido apenas para o ambiente de desenvolvimento e não será distribuídos nas versões estáveis pelo repositório do QGIS.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Tolerância de comprimento de linha | Real | Não | < DESCRIÇÃO DO PARÂMETRO >.

#### Algoritmos de ambiente

Esta é uma nova categoria de algoritmos, introduzida na versão 4.1 do DSGTools. Estes algoritmos serão utilizados para a configuração de parâmetros de todas as ferramentas do DSGTools.

Com este conjunto de algoritmos, busca-se facilitar a gerência do plugin por meio de sistemas independentes que tenham acesso à execução da mesma instância do QGIS em que se encontra o plugin. Assim, pode-se, por exemplo, configurar as ferramentas do DSGTools por meio do SAP - Sistema de Apoio à Produção.

**1. Set Free Hand tool parameters**

Nome traduzido proposto: `Definir parâmetros da Ferramenta à Mão Livre`.

Define os parâmetros que serão utilizados no funcionamento das `Ferramenta à Mão Livre` (aquisição e _reshape_) no QGIS.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
------------|:-------:|:-------:|------------------------------------
Tolerância de comprimento de linha | Real | Não | < DESCRIÇÃO DO PARÂMETRO >.