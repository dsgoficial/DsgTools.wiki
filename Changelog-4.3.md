## Alterações da versão 4.3

Visando a constante evolução e otimização das linhas de produção cartográfica, o DSGTools terá novas funcionalidades, melhorias de uso e de desempenho de ferramentas além de correção de _bugs_. Além disso, algumas mudanças foram feitas com o lançamento da nova versão LTR do QGIS ([QGIS Białowieża '3.22'](https://www.qgis.org/pt_BR/site/forusers/download.html)) e suas respectivas [alterações de API](https://qgis.org/api/api_break.html). 

## Nova funcionalidade

### Novo menu de classificação

O menu de classificação foi reestruturado com novas funcionalidades e correção de _bugs_ como duplicação de feições

## Novos algoritmos:

### Corretor ortográfico
O algoritmo verifica a ortografia das palavras de um campo baseado no dataset baixado através do _Download external data_ no Menu Barra de Ferramentas do DSGTools e cria um novo campo auxiliar com as divergências encontradas

### Verifica o UUID das feições
Verifica se os UUIDs estão corretos e, se a opção ```Consertar?``` for selecionado pelo usuário, corrige os UUIDs incorretos

### Verifica a sobreposição de curvas de nível
Verifica, baseado no valor da equidistância e se a curva é normal ou depressão, se as curvas fechadas estão empilhadas corretamente

### Identifica pequenos buracos
Retorna uma camada com os polígonos cuja área é menor que o valor inserido como tolerância

### Identifica interseções entre curvas de nível e linhas de drenagem
Retorna uma camada com as interseções diferentes de um único ponto entre as curvas de nível e as drenagens

### Carrega um shapefile
Carrega em um novo grupo todos os shapefiles da pasta selecionada

## Melhorias e correção de bugs

### Melhorias

Adequação dos processings de camadas para ser compatível com o SAP

Compatibilidade com QGIS 3.22

### Correção de _bugs_

Ferramenta de inspeção de feições, agora mostra a aproximação correta quando utilizado em linha ou áreas em latlong com porcentagem inferior a 100%

O problema onde a Ferramenta de Aquisição com Ângulos Retos e a Ferramenta de Aquisição à Mão Livre não atribuíam os valores padrões nos formulários da feição foi corrigido

Correção nos processings de geração de MI (Gerar Grid Sistematicamente e Gerar moldura sistemática à camada selecionada): remover MI que não existem


