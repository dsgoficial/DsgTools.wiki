Com estas ferramentas, é possível manipular camadas a partir de um banco de dados. Este conjunto de ferramentas do DsgTools permite que o usuário carregue camadas por categoria ou por classe, além de carregar estruturas auxiliares, ou seja, ajustes de cobertura terrestre. Esse menu pode ser acessado conforme mostrado na figura abaixo.

![ferramentas de camadas.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/4-ferramentas_de_camadas/camadas1.png)

## Carregar camadas

O `Carregar camadas` permite que camadas de diversos bancos de dados sejam carregados simultaneamente. A figura abaixo mostra o diálogo de carregamento vazio.

![janela de carregamento de camadas.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/4-ferramentas_de_camadas/camadas2.png)

Inicialmente, deve ser feito a seleção dos bancos de dados desejados (podendo ser PostGIS ou Spatialite). Vamos supor o carregamento de camadas de bancos EDGV 2.1.3 para o servidor "localhost". Isso pode ser visto na figura abaixo.

![seleção de um servidor.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/4-ferramentas_de_camadas/camadas3.png)

Podem ser selecionados múltiplos bancos, no caso da figura abaixo foi selecionado o banco _testes_. Usando os botões `>>`, `>`, `<`, `<<` é possível, respectivamente, carregar todos os bancos, carregar somente os selecionados, descarregar selecionados e descarregar todos os bancos previamente carregados. Após a seleção, é possível ver logo abaixo a opção de visualização das camadas disponíveis. Pode-se selecionar categorias (carregando-se, assim, todas as classes desta camada) ou classes.

![seleção de camadas de um banco de dados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/4-ferramentas_de_camadas/camadas4.png)

Da mesma forma como a seleção de bancos de dados, a seleção de categorias e classes funciona com o uso dos botões `>>`, `>`, `<`, `<<` presentes na parte inferior do diálogo, onde é possível, respectivamente, carregar todas as categorias/classes, carregar somente uma categoria/classe, descarregar uma categoria/classe e descarregar todas as categoria/classe previamente carregadas.

É possível selecionar estilos, previamente instalados, que se desejam carregar juntamente com as camadas. No caso da figura 48 serão carregadas todas as categorias do banco selecionado, mas somente as classes que já possuem elementos.

![camadas carregadas.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/4-ferramentas_de_camadas/camadas5.png)

## Criar moldura

Permite a criação de camadas de moldura (camadas que definem os limites de acordo com subdivisões bem definidas - e.g. MI).
