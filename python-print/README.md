# Print Function

- **Link:** https://www.hackerrank.com/challenges/python-print/problem
- **Trilha:** Python > Introduction
- **Dificuldade:** fácil (20 pontos)


### Tarefa

O código inicial incluído lê um número inteiro, `n`, da entrada padrão (STDIN).

Sem usar nenhum método de string, tente imprimir o seguinte:

`123...n`

Observe que `...` representa os valores consecutivos que ficam no meio.

Por exemplo, com `n = 5`, imprima a string `12345`.

### Formato da entrada

A primeira linha contém um número inteiro `n`.

### Restrições

- `1 ≤ n ≤ 150`

### Formato da saída

Imprima a lista de inteiros de `1` até `n` como uma string, sem espaços.

## O que o exercício quer

Você recebe `n` e imprime todos os números de `1` até `n`, grudados na mesma linha:

- **Começa em 1**, não em 0.
- **O `n` entra**: com `n = 3`, o 3 também aparece.
- **Tudo em uma linha só**, sem espaço e sem vírgula. Os três pontinhos do enunciado não são impressos, só querem dizer "e assim por diante".
- **Sem métodos de string**, como o `.join()`. A ideia é aprender a controlar o `print`.

## Exemplo

Entrada (também está em `exemplo.txt`):

```
3
```

| Volta | Número | A linha até agora |
|---|---|---|
| 1 | 1 | `1` |
| 2 | 2 | `12` |
| 3 | 3 | `123` |

Saída:

```
123
```

Com números de dois dígitos é igual. Para `n = 11`, a saída é `1234567891011`.

## A ferramenta: as opções do `print`

Normalmente, cada `print` pula para a linha de baixo no final. A opção `end` troca o que é escrito no fim:

```python
print("sol", end="-")
print("lua")
# sol-lua
```

A opção `sep` troca o que fica entre os valores de um mesmo `print` (o normal é um espaço):

```python
print("sol", "lua", "mar", sep="+")
# sol+lua+mar
```

O `range` também aceita onde começar. Ele sempre para antes do segundo número:

```python
for numero in range(5, 8):
    print(numero)
# 5
# 6
# 7
```

## Vocabulário

| Inglês | Português |
|---|---|
| included | incluído |
| code stub | código inicial, para você completar |
| without using | sem usar |
| string methods | métodos de string (`.join()`, `.replace()`...) |
| the following | o seguinte |
| note that | observe que |
| consecutive values | valores consecutivos, em sequência |
| in between | no meio, entre eles |
| from 1 through n | de 1 até n, incluindo o n |
| without spaces | sem espaços |

## Como testar

Dentro desta pasta:

```bash
python3 solucao.py < exemplo.txt
```

Deve aparecer `123`.
