São necessários ao funcionamento adequado do plugin os seguintes programas:

- [ <img src="https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/12-requisitos/qgis.png" width="32"> QGIS (2.14.1 ou superior) ](http://www.qgis.org/en/site/)
- [ <img src="https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/12-requisitos/postgresql.png" width="32"> PostgreSQL (9.3 ou superior) ](http://www.postgresql.org/)
- [ <img src="https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/12-requisitos/postgis.png" width="32"> PostGIS (2.0 ou superior) ](http://postgis.net/)
- [ <img src="https://raw.githubusercontent.com/wiki/lcoandrade/DsgTools/imagens/12-requisitos/spatialite.png" width="32"> SpatiaLite (4.2.0 ou superior) ](https://www.gaia-gis.it/fossil/libspatialite/index)

Para um melhor funcionamento é recomendado o uso do Plugin Multiple Layer Selection. Ele permite a seleção em múltiplas camadas, o que facilita a criação de feições complexas:


- [ ```diff + Erro ao mostrar a imagem Multiple Layer Selection (0.3 ou superior) ``` ](http://plugins.qgis.org/plugins/MultipleLayerSelection/)

__Usuários de Linux__

É necessário que se instale uma dependência para o funcionamento do plugin em Linux: a python-qt4-sql , a libqt4-sql-psql e a libqt4-sql-sqlite . Que pode ser instalada da seguinte forma:

- `sudo apt-get install python-qt4-sql`
- `sudo apt-get install libqt4-sql-psql`
- `sudo apt-get install libqt4-sql-sqlite` 