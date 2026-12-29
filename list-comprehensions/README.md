# List Comprehensions

- **Link:** https://www.hackerrank.com/challenges/list-comprehensions/problem
- **Trilha:** Python > Basic Data Types
- **Dificuldade:** fácil (10 pontos)


Vamos aprender sobre *list comprehensions* (compreensão de listas)!

### Tarefa

Você recebe três números inteiros, `x`, `y` e `z`, que representam as dimensões de um paralelepípedo (uma caixa), junto com um número inteiro `n`.

Imprima uma lista de todas as coordenadas possíveis `(i, j, k)` em uma grade 3D em que a soma `i + j + k` não seja igual a `n`. Aqui, `0 ≤ i ≤ x`, `0 ≤ j ≤ y` e `0 ≤ k ≤ z`.

Use list comprehensions em vez de vários loops, como exercício de aprendizado.

Por exemplo, com `x = 1`, `y = 1`, `z = 2` e `n = 3`, todas as permutações de `[i, j, k]` são:

```
[[0, 0, 0], [0, 0, 1], [0, 0, 2], [0, 1, 0], [0, 1, 1], [0, 1, 2], [1, 0, 0], [1, 0, 1], [1, 0, 2], [1, 1, 0], [1, 1, 1], [1, 1, 2]]
```

Imprima uma lista com os elementos cuja soma não é `n = 3`:

```
[[0, 0, 0], [0, 0, 1], [0, 0, 2], [0, 1, 0], [0, 1, 1], [1, 0, 0], [1, 0, 1], [1, 1, 0], [1, 1, 2]]
```

### Formato da entrada

Quatro números inteiros, `x`, `y`, `z` e `n`, cada um em uma linha separada.

### Restrições

- Imprima a lista em ordem lexicográfica crescente.

### Formato da saída

Uma única linha com a lista de todas as coordenadas `[i, j, k]` cuja soma não é `n`.

## O que o exercício quer

Monte todas as combinações de três números e jogue fora as que somam `n`:

- **`i` vai de 0 até `x`, `j` de 0 até `y` e `k` de 0 até `z`**, e os extremos entram.
- **Fica na lista** se a soma dos três for diferente de `n`.
- **Sai da lista** se a soma for igual a `n`.

"Ordem lexicográfica" é como a ordem do dicionário: compara o primeiro número, se empatar compara o segundo, e depois o terceiro. Se você percorrer `i`, depois `j`, depois `k`, a lista já sai nessa ordem, sem precisar ordenar.

## Exemplo

Entrada (também está em `exemplo.txt`), com `x = 1`, `y = 1`, `z = 1` e `n = 2`:

```
1
1
1
2
```

| i | j | k | Soma | Entra na lista? |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | sim |
| 0 | 0 | 1 | 1 | sim |
| 0 | 1 | 0 | 1 | sim |
| 0 | 1 | 1 | 2 | não, a soma é 2 |
| 1 | 0 | 0 | 1 | sim |
| 1 | 0 | 1 | 2 | não, a soma é 2 |
| 1 | 1 | 0 | 2 | não, a soma é 2 |
| 1 | 1 | 1 | 3 | sim |

Saída:

```
[[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]]
```

## A ferramenta: list comprehension

É um jeito curto de criar uma lista com um `for` dentro dos colchetes. Estes dois códigos fazem a mesma coisa:

```python
# com for normal
dobros = []
for numero in range(4):
    dobros.append(numero * 2)

# com list comprehension
dobros = [numero * 2 for numero in range(4)]

print(dobros)  # [0, 2, 4, 6]
```

Um `if` no final escolhe o que entra:

```python
print([numero for numero in range(6) if numero > 2])  # [3, 4, 5]
```

Dá para usar mais de um `for`. O da esquerda é o de fora:

```python
print([letra + cor for letra in "ab" for cor in "XY"])
# ['aX', 'aY', 'bX', 'bY']
```

O formato geral é: `[o que guardar  for ...  for ...  if condição]`

## Vocabulário

| Inglês | Português |
|---|---|
| list comprehension | compreensão de lista (criar lista em uma linha) |
| you are given | você recebe |
| cuboid | paralelepípedo, caixa |
| along with | junto com |
| coordinates | coordenadas |
| 3D grid | grade em três dimensões |
| sum | soma |
| is not equal to | não é igual a |
| rather than | em vez de |
| lexicographic increasing order | ordem lexicográfica crescente (como no dicionário) |

## Como testar

Dentro desta pasta:

```bash
python3 solucao.py < exemplo.txt
```

Deve aparecer `[[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]]`.
