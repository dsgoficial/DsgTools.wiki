[INCOMPLETO]

Entre uma série de mudanças de versões do QGIS, o DSGTools se modernizou e acompanhou as atualizações do _software_ por meio de correções de _bugs_, melhorias de desempenho e experiência de usuário além de algumas novas ferramentas.

Este lançamento é desenvolvido para a versão LTR atual do QGIS, a QGIS 3.10.6 - A Coruña, embora seja compatível com outras verões do QGIS, e é composto pelas novidades a seguir descritas.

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

Também redesenhada, a `Caixa de Ferramentas de Classificação` agora pode ser usada genericamente para quaisquer camadas vetoriais suportadas e carregadas no QGIS.

![gif de exemplo de funcionamento]()

#### Servidor de Processamento do DSGTools

Além da manutenção de algoritmos já existentes, foram adicionados alguns outros:

1. Algoritmo de Verificação de Regras Espaciais

![gif de exemplo de funcionamento]()

< INSERIR TABELA DE PARÂMETROS >

2. Simplificação de Douglas Peucker para Linhas

![gif de exemplo de funcionamento]()

< INSERIR TABELA DE PARÂMETROS >