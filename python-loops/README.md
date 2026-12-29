# Loops

- **Link:** https://www.hackerrank.com/challenges/python-loops/problem
- **Trilha:** Python > Introduction
- **Dificuldade:** fácil (10 pontos)


### Tarefa

O código inicial fornecido lê um número inteiro, `n`, da entrada padrão (STDIN). Para todos os inteiros não negativos `i < n`, imprima `i²`.

Por exemplo, com `n = 3`, a lista de inteiros não negativos menores que 3 é `[0, 1, 2]`. Imprima o quadrado de cada número em uma linha separada:

```
0
1
4
```

### Formato da entrada

A primeira e única linha contém o número inteiro `n`.

### Restrições

- `1 ≤ n ≤ 20`

### Formato da saída

Imprima `n` linhas, uma para cada `i`.

## O que o exercício quer

Você recebe `n` e passa por todos os números de `0` até `n - 1`, imprimindo o quadrado de cada um:

- **Começa em 0**, porque "não negativo" inclui o zero.
- **Para antes de `n`**, porque o enunciado diz `i < n` (menor, não menor ou igual).
- **O quadrado** é o número multiplicado por ele mesmo.

## Exemplo

Entrada (também está em `exemplo.txt`):

```
5
```

| i | Conta | Imprime |
|---|---|---|
| 0 | 0 × 0 | 0 |
| 1 | 1 × 1 | 1 |
| 2 | 2 × 2 | 4 |
| 3 | 3 × 3 | 9 |
| 4 | 4 × 4 | 16 |

O 5 não entra, porque 5 não é menor que 5.

Saída:

```
0
1
4
9
16
```

## A ferramenta: `for` e `range`

O `for` repete um bloco de código, e o `range` gera os números:

```python
for numero in range(3):
    print("volta", numero)

# volta 0
# volta 1
# volta 2
```

O `range(3)` começa em 0 e para antes do 3.

O operador `**` faz potência:

```python
print(2 ** 3)   # 8 (2 x 2 x 2)
print(10 ** 2)  # 100 (10 x 10)
```

## Vocabulário

| Inglês | Português |
|---|---|
| loop | laço, repetição |
| provided | fornecido |
| code stub | código inicial, para você completar |
| STDIN | entrada padrão (de onde o `input()` lê) |
| non-negative integers | inteiros não negativos (0, 1, 2, ...) |
| less than | menor que |
| square | quadrado (número vezes ele mesmo) |
| on a separate line | em uma linha separada |
| corresponding to each | correspondente a cada |

## Como testar

Dentro desta pasta:

```bash
python3 solucao.py < exemplo.txt
```

Devem aparecer `0`, `1`, `4`, `9` e `16`, um por linha.
