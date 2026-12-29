# Find the Runner-Up Score!

- **Link:** https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem
- **Trilha:** Python > Basic Data Types
- **Dificuldade:** fácil (10 pontos)


### Tarefa

Dada a folha de pontuação dos participantes do Dia do Esporte da sua universidade, você precisa encontrar a pontuação do vice-campeão. Você recebe `n` pontuações. Guarde-as em uma lista e encontre a pontuação do segundo colocado.

### Formato da entrada

1. A primeira linha contém `n`.
2. A segunda linha contém uma lista `A[]` de `n` números inteiros, separados por espaço.

### Restrições

- `2 ≤ n ≤ 10`
- `-100 ≤ A[i] ≤ 100`

### Formato da saída

Imprima a pontuação do vice-campeão.

## O que o exercício quer

Encontre a segunda maior pontuação **diferente** da lista:

- **Empate no primeiro lugar conta uma vez só.** Se dois participantes fizeram 6, os dois são campeões, e o vice é quem vem logo abaixo.
- **As pontuações podem ser negativas**, então cuidado ao começar uma variável com 0.

## Exemplo

Entrada (também está em `exemplo.txt`):

```
5
2 3 6 6 5
```

| Pontuação | Posição |
|---|---|
| 6 | campeão (aparece 2 vezes) |
| 5 | vice-campeão |
| 3 | terceiro |
| 2 | quarto |

A maior pontuação é 6 e a segunda maior é 5.

Saída:

```
5
```

Outro caso, só com negativos: para `-5 -2 -2 -9`, a maior é `-2` e a resposta é `-5`.

## A ferramenta: `list`, `set`, `sorted` e índices

O código inicial do site usa `map`, que só pode ser percorrido uma vez. Transforme em lista para usar à vontade:

```python
notas = map(int, "7 1 7".split())
print(max(notas))  # 7
print(list(notas)) # [] (o max já gastou tudo)

notas = list(map(int, "7 1 7".split()))
print(max(notas))  # 7
print(notas)       # [7, 1, 7]
```

O `set` guarda os valores sem repetição, mas sem garantir a ordem:

```python
print(len(set(["uva", "kiwi", "uva"])))  # 2
```

O `sorted` devolve uma lista em ordem crescente:

```python
print(sorted([30, 10, 20]))  # [10, 20, 30]
```

Índices negativos contam a partir do fim da lista:

```python
letras = ["a", "b", "c", "d"]
print(letras[-1])  # d (o último)
```

## Vocabulário

| Inglês | Português |
|---|---|
| runner-up | vice-campeão, segundo colocado |
| score | pontuação |
| score sheet | folha de pontuação |
| Sports Day | Dia do Esporte |
| you are required to | você precisa |
| store them in a list | guarde-as em uma lista |
| array | lista de valores |
| each separated by a space | separados por espaço |
| maximum | máximo, o maior |
| hence | portanto |

## Como testar

Dentro desta pasta:

```bash
python3 solucao.py < exemplo.txt
```

Deve aparecer `5`.
