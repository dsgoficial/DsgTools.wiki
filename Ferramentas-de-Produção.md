O DsgTools está construindo um conjunto de ferramentas de produção que possam auxiliar os usuários em suas atividades de produção de geoinformação. Abaixo é possível acessar a primeira ferramenta disponível. A ferramenta de reclassificação de feições.

![Ferramentas de Produção no DSG Tools](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao1.png)

## Realizar Validação de Banco de Dados

As ferramentas de validação atualmente disponíveis são capazes de identificar e resolver diversos problemas geométricos que ocorrem no processo de produção de geoinformação vetorial. Essas ferramentas são um primeiro passo na garantia da qualidade geométrica. Elas podem ser acessadas pelo menu principal ou pelo botão ![](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/botao.png).Nos itens seguintes será mostrado o objetivo de cada ferramenta e como usá-las.

### Visão Geral

O primeiro passo para usar as ferramentas de validação é selecionar o banco de dados EDGV que se deseja validar geometricamente. Isso se faz clicando no botão "Abrir" como se pode ver na figura 55.

![escolhendo um banco](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao2.png)

Com a seleção do banco de dados desejado é possível ver a lista de processos disponíveis. Atualmente existem 20 processos disponíveis. Na próxima seção serão analisados, em detalhes, cada um desses processos.

### Processos Disponíveis

Todos os processos funcionam em todas as camadas existente no banco de dados selecionado. Existem processos de identificação de erros e processos de correção de erros.

Os processos de identificação apenas levantam flags (erros marcados para posterior análise do operador) enquanto que os processos de correção executam modificações nas camadas, deixando-as em modo edição para posterior análise do operador. Caso tudo esteja conforme o esperado, o operador pode salvar as modificações e prosseguir com a validação.

A figura seguinte mostra os processos disponíveis e o botão para rodar os processos em destaque.

![processos disponíveis](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao3.png)

Todos os processos necessitam de parâmetros para serem executados, eles são diferentes de acordo com cada processo a menos da seleção de classes. Os processos podem ser rodados em apenas um conjunto de classes, permitindo ao usuário do DSGTools mais rapidez na correção de problemas específicos de uma dada classe.

__Colar camada em camada__

Este processo atrai uma camada para outra camada, ou seja, funciona entre camadas. Este processo é util para garantir a resolução de problemas de sobreposição e vazios (gaps) entre as camadas selecionadas. O processo necessita que uma classe seja determinada como referência, desta forma todas as feições da outra classe serão atraídas para a referência. A figura abaixo mostra problemas de vazio entre camadas.

![problemas de gap e sobreposição](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao4.png)

Para resolver este problema o processo será rodado com os parâmetros presentes na figura abaixo.

![parâmetros do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao5.png)

O resultado pode ser visto na figura abaixo.

![problema resolvido](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao6.png)

__Colar geometrias__

Processo que usa o GRASS de forma semelhante ao "Limpar geometrias", porém ele apenas executa o snap. Este processo funciona dentro de uma camada e não entre camadas. Na figura abaixo podemos ver uma geometria com erro de aquisição.

![geometria com erro](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao7.png)

Após rodar o processo o resultado é o seguinte com os parâmetros da figura 61 temos o resultado apresentado na figura 62.

![parâmetros do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao8.png)

![geometria após o Colar (Snap)](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao9.png)

__Colar linhas na moldura__

O processo de colar linhas na moldura prolonga linhas e faz o snap das mesmas para a moldura do produto. O processo densifica a moldura criando novos vértices nela que são usados no processo de fechamento de áreas usado no processo "Fechar polígonos de Cobertura Terrestre". Da mesma forma como o processo de identificação de linhas pequenas é necessário que o operador informe a tolerância para o processo e as classes que serão processadas no diálogo mostrado abaixo.

![parâmetros do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao10.png)

O funcionamento do processo trabalha em situações como a presente na figura 64.

![funcionamento do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao11.png)

Gerando o resultado presente na figura 65.

![resultado do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao12.png)

__Colar na grade__

Este processo funciona com o uso da função ST_SnapToGrid do PostGIS, que cola todos os pontos da geometria num grid regular. O objetivo desta ferramenta é ajustar a precisão das coordenadas. Ele é essencial para que os processamentos topológicos corretamente, para garantir que, por exemplo, duas geometrias se toquem de fato.

Sem o uso desse processo, mesmo que duas geometrias teoricamente se toquem (por terem sido adquiridas com o snap do QGIS ligado), não é possível obter o resultado esperado de uma relação de "toca" por exemplo.

Resumindo, esse processo deve ser rodado para, por exemplo, transformar uma coordenada com 17 casas decimais para uma coordenada com apenas 3 casa decimais (ficando limitada aos milímetros, o que é suficiente).

Os parâmetros desse processo são os presentes na figura abaixo.

![parâmetros do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao13.png)

__Desagregar geometrias__

Esse processo separa multigeometrias facilitando o processamento das mesmas pelo banco de dados. Ou seja, caso se tenha um arquipélago com um único ID no banco de dados, eles serão separados criando um ID para cada ilha componente do arquipélago.

__Fechar polígonos de Cobertura Terrestre__

Para este processo funcionar é necessário que já haja uma configuração de cobertura terrestra já existente para o banco de dados selecionado. O processo de configuração de cobertura terrestre pode ser visto em Cobertura Terrestre.

O processo funciona realizando a criação de polígonos delimitados por feições lineares conforme estipulado na configuração de cobertura terrestre. Para cada área criada é feita a verificação da existência ou não de centróides (feições pontuais que contém os atributos da área delimitada). Caso haja apenas um centróide todos os atributos são copiados para a classe correspondente, finalizando a criação do polígono componente da cobertura terrestre. Caso não haja centróide ou haja centróides conflitantes em uma mesma área há a criação de flags para posterior intervenção do operador.

A figura 67 mostra um exemplo de uso da ferramenta.

![comparativo antes e depois do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao14.png)

__Forçar validade de geometrias__

![comparativo antes e depois do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao15.png)

Esse processo funciona com o uso da função ST_MakeValid do PostGIS. Ele roda em todas as feições levantadas pelo processo "Identificar geometrias inválidas". A figura 68 mostra o antes e depois do processo para um caso de auto interseção.

![comparativo antes e depois do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao16.png)

__Identificar geometrias duplicadas__

Processo que identifica geometrias repetidas no banco de dados. Para cada geometria duplicada é levantada uma flag.

__Identificar geometrias inválidas__

Este processo funciona com o uso da função ST_IsValid do PostGIS. Sendo assim, polígonos com auto interseção ou conforme os presentes na figura 69 são inválidos e, portanto, identificados por meio de flags.

![comparativo antes e depois do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao17.png)

__Identificar geometrias não simples__

O processo funciona gerando flags para geometrias não simples. O conceito pode ser visto na figura 70 onde os elementos (b) e (d) são não simples e os elementos (a) e (c) são simples.

![comparativo antes e depois do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao17.png)

__Identificar linhas pequenas__

Este processo funciona de maneira simples, ele apenas identifica, de acordo com um comprimento limite, linhas pequenas e levanta flags para cada uma delas.

__Identificador de vértices próximos a arestas__

Este processo necessita da entrada de uma tolerância pelo operador para identificar os vértices que são considerados errôneos por estarem muito próximo a arestas. A entrada da tolerância é feita por meio da janela da figura 71 que é mostrada ao operador no momento da execução do processo.

![parâmetros do processo Vértices Próximos a Arestas](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao18.png)

O funcionamento pode ser exemplificado com o uso da feição mostrada na figura 72. O vértice em destaque com o quadrado amarelo será identificado e levantado como flag por estar a uma distância menor que a tolerância da aresta presente logo abaixo dele.

![funcionamento do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao19.png)

__Identificar áreas pequenas__

Processo que funciona exatamente como o "Identificar linhas pequenas", porém a tolerância usada é a área mínima a ser usada.

__Identificar ângulos fora de limites__

Este processo funciona identificando vértices de feições do tipo linha e área que formam ângulos fora de um limite pré-estabelecido. Este limite deve ser entrado pelo operador no momento de execução do processo. Na figura 73 pode-se ver a entrada do valor de 10° como limite.

![parâmetros do processo](https://github.com/jpesperidiao/PFC16/blob/master/imagens/6-ferramenta_de_producao/producao20.png)

Considere que as feições analisadas são conforme a figura 74.

## Ferramenta de (Re)Classificação de feições

## Criar Moldura

## Construir Estruturas Complexas

## Linha Cotadora

## Visualizador de Code List e Valores

## Ferramenta de Área Mínima

## Ferramenta de Inspeção de Feições

## Ferramenta de Gerência de Estilo