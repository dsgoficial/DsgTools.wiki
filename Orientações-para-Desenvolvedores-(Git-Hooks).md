## Versionamento das distribuições em desenvolvimento

Considerando o alto dinamismo do código das versões em desenvolvimento, foi proposto a adição do último _commit_ realizado à _tag_ de versão das distribuições `dev` (e.g. `4.0-dev_40e7fbadcf4fb92229c281122b64b276d5c0ab94`), de modo a facilitar a identificação de _bugs_ e acompanhamento dos _issues_ abertos.

Para isso, considerou-se:

- toda e qualquer informação de versão é lida/registrada no arquivo de metadados exigido pelo QGIS (`metadata.txt`);
- recuperação do último _commit_ por meio do uso de `Git Hooks`;
- o registro e atualização dos _hooks_ serem utilizados deve ser parte do repositório da aplicação, uma vez que toda e qualquer mudança deve ser replicável para os demais desenvolvedores.

## Procedimentos

Para o correto funcionamento dos _hooks_ criados para o funcionamento do DSGTools, executar os passos:

1. clonar o repositório do DSGTools;
> ```sh
> git clone https://github.com/dsgoficial/DsgTools
> ```
2. ir ao diretório base do DSGTools;
> ```sh
> cd DsgTools
> ```
3. configurar a variável referente ao diretório de _hooks_ do git para a pasta com os _hooks_ do DSGTools;
> ```sh
> git config core.hooksPath hooks/
> ```

## Informações Complementares

Vale destacar alguns pontos:

- o nome do arquivo dentro da pasta _hook_ define o "instante" de execução do _script_ durante o processo de funcionamento do git;
- o arquivo deve ser executável (```chmod +x file```);
- não há restrição de linguagem, mas há de se observar o que consta no item anterior. A adição de _shebangs_ (`#!/usr/bin/python`) no começo do arquivo é importante para a definição de qual executável irá "usar" o _script_;
- como **a modificação de qualquer arquivo no repositório altera a _hash_ do _commit_**, o _hash_ associado às versões dev são referentes ao _commit_ **anterior ao mais recente** (logo, **o último _commit_ que já foi realizado**); e
- versões estáveis não possuem um _commit_ associado à sua _tag_.

## Links de apoio

- [https://www.darrenlester.com/blog/including-hooks-in-a-git-repository](https://www.darrenlester.com/blog/including-hooks-in-a-git-repository)
- [Documentação `Git Hooks`](https://git-scm.com/docs/githooks)