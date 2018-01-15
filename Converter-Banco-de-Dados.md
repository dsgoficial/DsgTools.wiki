O DsgTools permite que sejam feitas conversões de bancos de dados EDGV. A conversão pode ser feita de PostGIS para SpatiaLite e de SpatiaLite para PostGIS.

Para realizar a conversão, o usuário precisa definir como será feita a conversão dos dados. Caso seja de PostGIS para SpatiaLite não há a necessidade de se escolher como a conversão será feita pois o PostGIS é um banco que garante a integridade de seus dados de acordo com o previsto na EDGV. Caso seja feita de SpatiaLite para PostGIS o usuário deve escolher como proceder durante a conversão. Neste caso existem duas opções:

- somente converter o que estiver estritamente compatível com a EDGV; e
- os dados executando um reparação de dados defeituosos (Usar valores padrão e -9999 para os dados que devem ser não-nulos).

Para iniciar uma conversão o usuário deve escolher entre um dos dois tipos disponíveis, postgis2spatialite ou spatialite2postgis, como se pode ver na figura abaixo.

![iniciar conversão bancos de dados.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/11-conv_bd/converter1.png)

Com a escolha feita, deve se escolher o banco de entrada e o banco de saída. Deve se lembrar que  ___os bancos devem estar previamente criados___.

![exemplo de preenchimento de dados para conversão PostGIS-SpatiaLite.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/11-conv_bd/converter2.png)

Com os bancos de entrada e saída definidos só resta clicar em  `Converter`  e esperar o processamento. Dependendo do tamanho o banco o processo pode levar diversos minutos. Após a conversão aparecerá um resumo das atividades executadas para o usuário verificar se tudo foi convertido corretamente.

![log de conversão.](https://raw.githubusercontent.com/wiki/dsgoficial/DsgTools/imagens/11-conv_bd/converter3.png)