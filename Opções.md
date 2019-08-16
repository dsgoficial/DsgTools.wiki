O DSGTools fornece um módulo de `Opções` a fim de melhor adaptar as ferramentas disponibilizadas pelo DSGTools à linha de produção que a emprega.

Neste módulo, há a possibilidade de se definir alguns parâmetros das feraramentas `DSGTools: Ferramenta de Aquisição à Mão Livre`, `DSGTools: Seletor Genérico`, `DSGTools: Ferramenta de Aquisição com Ângulos Retos` e `DSGTools: Ferramenta de Informações de Raster`.

## Parâmetros de `DSGTools: Ferramenta de Aquisição à Mão Livre`

| Parâmetro | Tipo | Descrição |
|------------|:-------:|------------------------------------|
| Tolerância | Real | . |
| Iterações de suavização | Inteiro | . |
| _Offset_ de suavização | Real | . |
| Iterações de algoritmo | Inteiro | . |
| Nr. de pontos removidos ao desfazer ação | Inteiro | . |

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
