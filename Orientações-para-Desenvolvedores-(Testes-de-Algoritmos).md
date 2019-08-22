## O uso de _unit tests_ no DSGTools

A fim de garantir a qualidade de resultados e a consistência de resultados dos algoritmos disponibilizados pelo [DSGTools Provider](https://github.com/dsgoficial/DsgTools/wiki/DSGTools:-Provedor-de-Algoritmos), introduziu-se um protótipo de _Unit Test_.

Neste protótipo, há apenas os testes para algoritmos de saída simples:

- os que geram uma camada de saída de _flags_ apontadas;
- os que geram uma camada de saída de _output_ (camada derivada da de entrada, porém não é a mesma); e
- algoritmos que alteram a própria camada de entrada e, assim, a saída seria "ela mesma".

Ressalta-se que, devido às traduções serem um fator que adultera o teste de comparação (a camada exportada fica com a mensagem traduzida enquanto a de execução depende da seleção do usuário no momento), escolheu-se padronizar que **todas as os testes deverão ser realizado com o QGIS em INGLÊS**.

## Funcionamento dos testes

Os testes possuem um comportamento simples:

1. ler as camadas de entrada do algoritmo a ser testado da base de dados de testes (e.g. `banco_capacitacao.sqlite`);
2. executar o algoritmo a ser testado e alocar a camada de saída, se houver, a uma variável;
3. ler a camada de resultados esperados da base de dados de resultados esperados (`~/DsgTools/tests/expected_outputs/NOMEALG/test_NRTEST`)
> repare que NOMEALG refere-se ao nome do algoritmo a ser executado (e.g. `identifyoverlaps`) e NRTEST é o índice dos parâmetros do _test case_ conforme consta no mapa de parâmetros de testes apresentado no método [`algorithmParameters`](https://github.com/dsgoficial/DsgTools/blob/4414187223a07a51c950586a910bbdeec2920ec8/tests/test_ValidationAlgorithms.py#L215)
4. comparar o resultado de execução com a camada de saída esperada.

## Registrando um novo teste

Os testes buscam abarcar casos de uso da ferramenta em situação de produção e, assim, é necessário que um mesmo algoritmo seja testado sob diversos cenários possíveis. Assim, pode-se adicionar vários _test cases_ há um mesmo algoritmo.

### Adicionando um _test case_ para um algoritmo já registrado

O primeiro cenário apresentado é o de simples adição de um cenário de testes a um algoritmo que já possui sua estrutura criada e já possui ao menos um _test case_ criado e em funcionamento.

----
Suponha que se deseja adicionar um teste ao algoritmo `dsgtools:identifyduplicatedfeatures` e que o objeto de parâmetros de testes seja:

```python
parameters = {
            "dsgtools:identifyduplicatedfeatures" : [
                {
                    '__comment' : "'Normal' test: checks if it works.",
                    'ATTRIBUTE_BLACK_LIST' : [],
                    'FLAGS' : "memory:",
                    'IGNORE_PK_FIELDS' : True,
                    'IGNORE_VIRTUAL_FIELDS' : True,
                    'INPUT' : self.getInputLayers(
                            'sqlite', 'banco_capacitacao',
                            ['cb_rel_ponto_cotado_altimetrico_p']
                        )[0],
                    'SELECTED' : False
                }
            ]
}
```

> Da observação do objeto de parâmetros, nota-se que há apenas um mapa de parâmetros de execução deste algoritmo. Assim, sabe-se que o novo teste de execução será o segundo (e.g. `NREXEC = 2`).
> Repare que o parâmetro `INPUT` recebe uma camada lida do banco de testes `banco_capacitacao`, que é um `sqlite`. No caso pré-existente, lê-se a camada `cb_rel_ponto_cotado_altimetrico_p` deste banco.

----

Para a adição de um teste que, por exemplo, verifique se o resultado esperado na camada `gpkg:testes_wgs84.camada_linha_1`, que foi alterada da maneira desejada, e, neste caso, deseja-se considerar os campos virtuais, temos que os parâmetros são:

```python
{
    '__comment' : "'Virtual field test: testing behaviour when virtual fields are not ignored.",
    'ATTRIBUTE_BLACK_LIST' : [],
    'FLAGS' : "memory:",
    'IGNORE_PK_FIELDS' : False,
    'IGNORE_VIRTUAL_FIELDS' : True,
    'INPUT' : self.getInputLayers(
            'gpkg', 'testes_wgs84',
            ['camada_linha_1']
        )[0],
    'SELECTED' : False
}
```

> O parâmetro `__comment` serve apenas para descrever o teste para os demais desenvolvedores. Deve ser sucinto, claro e direto.

Assim, para se adicionar o novo teste, deves-e:

1. confirmar que o QGIS está em inglês;
2. executar o algoritmo normalmente pelas diversas opções de execução do QGIS;
3. confirmar se o resultado é o esperado manualmente/visualmente;
4. adicionar o novo conjunto de parâmetros ao mapa de parâmetros do método [`algorithmParameters`](https://github.com/dsgoficial/DsgTools/blob/4414187223a07a51c950586a910bbdeec2920ec8/tests/test_ValidationAlgorithms.py#L215)

Assim, o mapa de parâmetros passa a ser:

```python
parameters = {
        "dsgtools:identifyduplicatedfeatures" :     [
            {
                '__comment' : "'Normal' test: checks if it works.",
                'ATTRIBUTE_BLACK_LIST' : [],
                'FLAGS' : "memory:",
                'IGNORE_PK_FIELDS' : True,
                'IGNORE_VIRTUAL_FIELDS' : True,
                'INPUT' : self.getInputLayers(
                        'sqlite', 'banco_capacitacao',
                        ['cb_rel_ponto_cotado_altimetrico_p']
                    )[0],
                    'SELECTED' : False
            },
            {
                '__comment' : "'Virtual field test: testing behaviour when virtual fields are not ignored.",
                'ATTRIBUTE_BLACK_LIST' : [],
                'FLAGS' : "memory:",
                'IGNORE_PK_FIELDS' : False,
                'IGNORE_VIRTUAL_FIELDS' : True,
                'INPUT' : self.getInputLayers(
                        'gpkg', 'testes_wgs84',
                        ['camada_linha_1']
                    )[0],
                'SELECTED' : False
            }
        ]
}
```

5. exportar a camada de saída (observar os casos apontados na primeira parte deste documento) como Geopackage com o nome test_**2** (uma vez que `NREXEC = 2`) tanto para o arquivo, quanto para a camada.

> IMPORTANTE: não altere definições da camada de saída (CRS, nome de atributo, etc) e atenção com a coluna de chave primária: se já existir uma coluna `OGC_FID` use `fid` (e vice-versa)!

5. salve o arquivo exportado no diretório `~/DsgTools/tests/expected_outputs/identifyduplicatedfeatures` (uma vez que `ALGNAME = identifyduplicatedfeatures`).