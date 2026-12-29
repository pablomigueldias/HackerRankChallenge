# Python If-Else

- **Link:** https://www.hackerrank.com/challenges/py-if-else/problem
- **Trilha:** Python > Introduction
- **Dificuldade:** fácil (10 pontos)


### Tarefa

Dado um número inteiro `n`, execute as seguintes ações condicionais:

- Se `n` é ímpar, imprima `Weird`
- Se `n` é par e está no intervalo de `2` a `5`, incluindo os extremos, imprima `Not Weird`
- Se `n` é par e está no intervalo de `6` a `20`, incluindo os extremos, imprima `Weird`
- Se `n` é par e maior que `20`, imprima `Not Weird`

### Formato da entrada

Uma única linha contendo um número inteiro positivo, `n`.

### Restrições

- `1 ≤ n ≤ 100`

### Formato da saída

Imprima `Weird` se o número for estranho. Caso contrário, imprima `Not Weird`.

## O que o exercício quer

Você recebe um número e decide entre duas respostas, `Weird` (estranho) ou `Not Weird` (não estranho):

- **É ímpar?** É sempre estranho, não importa o tamanho.
- **É par?** Aí depende da faixa em que ele está: 2 a 5, 6 a 20, ou acima de 20.

"Inclusive" quer dizer que os extremos contam: o 6 e o 20 fazem parte da faixa de 6 a 20.

Imprima o texto exatamente como está no enunciado, em inglês e com as mesmas maiúsculas.

## Exemplo

Entrada (também está em `exemplo.txt`):

```
3
```

Saída:

```
Weird
```

O que acontece com vários valores de `n`:

| n | Par ou ímpar | Faixa | Saída |
|---|---|---|---|
| 3 | ímpar | não importa | `Weird` |
| 4 | par | 2 a 5 | `Not Weird` |
| 6 | par | 6 a 20 | `Weird` |
| 20 | par | 6 a 20 | `Weird` |
| 24 | par | maior que 20 | `Not Weird` |

## A ferramenta: `if`, `elif`, `else` e `%`

O Python testa as condições de cima para baixo e executa só o primeiro bloco verdadeiro:

```python
idade = 15

if idade < 12:
    print("crianca")
elif 12 <= idade <= 17:   # intervalo com os extremos incluidos
    print("adolescente")  # imprime este
else:
    print("adulto")
```

O operador `%` dá o resto da divisão:

```python
print(10 % 3)  # 1 (10 dividido por 3 dá 3 e sobra 1)
print(12 % 3)  # 0 (divisão exata)
```

Pense: qual é o resto quando você divide um número par por 2? E um ímpar?

## Vocabulário

| Inglês | Português |
|---|---|
| given an integer | dado um número inteiro |
| perform | executar, realizar |
| conditional actions | ações condicionais |
| odd | ímpar |
| even | par |
| weird | estranho |
| inclusive range | intervalo com os extremos incluídos |
| greater than | maior que |
| otherwise | caso contrário |

## Como testar

Dentro desta pasta:

```bash
python3 solucao.py < exemplo.txt
```

Deve aparecer `Weird`.

Para testar outro número:

```bash
echo 24 | python3 solucao.py
```

Deve aparecer `Not Weird`.
