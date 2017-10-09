Tendo sido executada com sucesso a criação de um banco de dados, torna-se possível a manipulação de camadas. Este submenu do DSG Tools permite ao usuário carregar camadas por categoria e por classe, além de carregar estruturas auxiliares, ou seja, ajustes de cobertura terrestre. Esse menu pode ser acessado conforme mostrado na figura abaixo.

![ferramentas de camadas 1](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/4-ferramentas_de_camadas/camadas1.png)

## Carregar camadas

O carregar camadas permite que camadas de diversos bancos de dados sejam carregados simultaneamente. A figura abaixo mostra o diálogo de carregamento vazio.

![ferramentas de camadas 2](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/4-ferramentas_de_camadas/camadas2.png)

Inicialmente deve ser feito a seleção dos bancos de dados desejados (podendo ser PostGIS ou Spatialite). Vamos supor o carregamento de camadas de bancos EDGV 2.1.3 para o servidor "local". Isso pode ser visto na figura abaixo.

![ferramentas de camadas 3](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/4-ferramentas_de_camadas/camadas3.png)

Podem ser selecionados múltiplos bancos, no caso da figura abaixo serão selecionados os 2 bancos existentes para carregamento. Usando os botões >>, >, <, << é possível, respectivamente, carregar todas os bancos, carregar somente os selecionados, descarregar selecionados e descarregar todos os bancos previamente carregados. Com a seleção, é possível ver logo abaixo a opção de visualização de classes ou categorias. Isso é feito com a marcação de "Mostrar classes" ou "Mostrar categorias". Neste exemplo serão carregadas camadas por categoria como se pode ver na figura abaixo.

![ferramentas de camadas 4](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/4-ferramentas_de_camadas/camadas4.png)

Da mesma forma como a seleção de bancos de dados, a seleção de categorias e classes funciona com o uso dos botões >>, >, <, << presentes na parte inferior do diálogo, onde é possível, respectivamente, carregar todas as categorias/classes, carregar somente uma categoria/classe, descarregar uma categoria/classe e descarregar todas as categoria/classe previamente carregadas.

Com a seleção pronta, deve ser definido as primitivas que se desejam carregar, inicialmente todas estão marcadas. Há ainda a possibilidade de se carregar somente camadas com elementos para evitar a carga completa do banco. Também é possível somente carregar camadas pai (camadas do topo da hierarquia conforme previsto na ET-EDGV) e também é possível selecionar estilos, previamente instalados, que se desejam carregar juntamente com as camadas. No caso da figura xx serão carregadas todas as categorias dos bancos selecionados, mas somente as classes que já possuem elementos.

![ferramentas de camadas 5](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/4-ferramentas_de_camadas/camadas5.png)

## Carregar estrutura auxiliar

Este menu permite que ajustes de cobertura terrestres sejam carregados como camadas no QGIS para que o usuário possa realizar a aquisição de centróides e linhas delimitadoras. Ao ser selecionado o usuário verá o seguinte diálogo.

![carregando estrutura auxiliar](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/4-ferramentas_de_camadas/camadas6.png)

Basta selecionar o banco desejado e caso haja um ajuste de cobertura definido para ele será possível vê-lo como na figura mostrada abaixo.

![mostrando ajuste de cobertura terrestre](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/4-ferramentas_de_camadas/camadas7.png)

Clicando-se em OK, o DSGTools carregará a estrutura auxiliar como se pode ver na figura abaixo.

![estrutura auxiliar carregada](https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/4-ferramentas_de_camadas/camadas8.png)