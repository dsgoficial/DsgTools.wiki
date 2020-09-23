O DSGTools fornece um módulo de `Opções` a fim de melhor adaptar as ferramentas disponibilizadas pelo DSGTools à linha de produção que a emprega.

Neste módulo, há a possibilidade de se definir alguns parâmetros das feraramentas `DSGTools: Ferramenta de Aquisição à Mão Livre`, `DSGTools: Seletor Genérico`, `DSGTools: Ferramenta de Aquisição com Ângulos Retos` e `DSGTools: Ferramenta de Informações de Raster`.

## Parâmetros de `DSGTools: Ferramenta de Aquisição à Mão Livre`

| Parâmetro | Tipo | Descrição |
|------------|:-------:|------------------------------------|
| Tolerância | Real | Distância usada como tolerância para o algoritmo de Douglas Peucker usado para simplificação **inicial**: distância entre um nó a corda que une os nós adjacentes |
| Iterações de suavização | Inteiro | Indica a quantidade de vezes que o algoritmo de suavização será aplicado |
| _Offset_ de suavização | Real | Distância máxima que os vértices poderão ser movidos durante a suavização |
| Iterações de algoritmo | Inteiro | Indica a quantidade de vezes que o algoritmo da ferramenta será aplicado |
| Nr. de pontos removidos ao desfazer ação | Inteiro | Número máximo de vértices que podem ser deletados da geometria durante o desenho |
| Tolerância final de simplificação | Real | Distância usada como tolerância para o algoritmo de Douglas Peucker usado para simplificação **final**: distância entre um nó a corda que une os nós adjacentes |

## Parâmetros de `DSGTools: Seletor Genérico`

A ferramenta `DSGTools: Seletor Genérico`, por padrão, ignora a camada de limites nas linhas de produção da DSG. Por meio desta opção, é possível retirar esta condicionante ou adicionar outros nomes de camadas carregados a serem ignorados pelo seletor.

## Parâmetros de `DSGTools: Ferramenta de Aquisição com Ângulos Retos`

| Parâmetro | Tipo | Descrição |
|------------|:-------:|------------------------------------|
Distância mínima para segmento (metros) | Real | Tamanho mínimo que um segmento do polígono a ser adquirido pode ter de modod a ser considerado válido (permitido sua aquisição).

## Parâmetros de `DSGTools: Ferramenta de Informações de Raster`

| Parâmetro | Tipo | Descrição |
|------------|:-------:|------------------------------------|
Precisão da ferramenta Definir Valor de Pontos (quantidade de casas decimais) | Inteiro | Precisão definida aos valores de bandas capturadas de raster ao serem inseridos como atributo da camada de pontos desejada.

## Parâmetros de `DSGTools: Barra de Ferramentas de Validação`

| Parâmetro | Tipo | Descrição |
|------------|:-------:|------------------------------------|
| Diretório de leitura dos modelos | Escolha | Permite escolher qual a pasta contém os modelos a serem adicionados às ferramentas de validação |
| Carregar automaticamente as camadas de saída para a área de trabalho do QGIS | Booleano | . |
| Pedir a confirmação do usuário antes de executar os modelos | Booleano | . |
| Remover os modelos adicionados quando sair da aplicação | Booleano | . |
