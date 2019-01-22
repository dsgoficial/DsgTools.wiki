Os processos de validação do DSGTools foram migrados pra estrutra disponibilizada pela ferramenta _`Processing`_ do próprio QGIS, por meio da criação de um provedor de algoritmos do DSGToools, tal qual o do GRASS, por exemplo.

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
----|-------|----|--------------- 
Camada de polígonos de entrada | Camada vetorial | Não | Camada a ser processada em busca de feições do tipo "rosquinha" de primitiva tipo polígono.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Camada externa | Camada vetorial | Não | Camada na qual serão exibidas as feições representativas da parte externa das feições com buraco.
Buraco | Camada vetorial | Não | Camada na qual serão exibidas as feições representativas da parte interna (buraco) das feições com buraco.

## Processos de correção

### Remover feições duplicadas

Processo que identifica e remove feições com um mesmo conjunto de atributos e geometrias iguais.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
----|-------|----|--------------- 
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de feições duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Campos a ignorar | Lista de atributos | Sim | Atributos que devem ser ignorados pelo algoritmo quando for comparar as feições.
Ignorar campos virtuais | Booleano | Não | Indica se o algoritmo deve levar atributos virtuais gerados pelo usuário em consideração quando for comparar feições.
Ignorar campos de chaves primárias | Booleano | Não | Indica se o algoritmo deve levar atributos usados como chaves primárias (e.g. ID) gerados pelo usuário em consideração quando for comparar feições.

### Remover geometrias duplicadas

Processo que identifica e remove feições com geometrias iguais (não considera o conjunto de atributos das feições).

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
----|-------|----|--------------- 
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de feições duplicadas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.

### Remover linhas pequenas

Processo que identifica e remove feições de primitiva do tipo linha com comprimentos menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
----|-------|----|--------------- 
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de linhas pequenas.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de comprimento de linha | Real | Não | Indica o comprimento mínimo que uma linha pode ter para que não seja considerada pequena.

### Remover polígonos pequenos

Processo que identifica e remove feições de primitiva do tipo polígono com áreas menores que a tolerância.

Os parâmetros do processo são descritos na tabela abaixo, seguindo a ordem em que são apresentados na interface:

Parâmetro | Tipo | Opcional | Descrição
----|-------|----|--------------- 
Camada de entrada | Camada vetorial | Não | Camada a ser processada em busca de polígonos pequenos.
Processar apenas feições selecionadas | Booleano | Não | Indica se o algoritmo deve ser executado apenas para as feições selecionadas da camada de entrada.
Tolerância de área | Real | Não | Indica a área mínima que um polígono pode ter para que não seja considerado pequeno.
