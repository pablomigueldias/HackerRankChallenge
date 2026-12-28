# collections.Counter()

- **Link:** https://www.hackerrank.com/challenges/collections-counter/problem
- **Trilha:** Python > Collections
- **Dificuldade:** fácil (10 pontos)


Um *counter* (contador) é um container que guarda os elementos como chaves de um dicionário, e a quantidade de cada um como valor.

### Tarefa

Raghu é dono de uma loja de sapatos. A loja tem `X` sapatos.
Ele tem uma lista com o tamanho de cada sapato da loja.
Há `N` clientes, e cada um aceita pagar o valor `x_i` somente se conseguir o sapato do tamanho que deseja.

Sua tarefa é calcular quanto dinheiro Raghu ganhou.

### Formato da entrada

1. A primeira linha contém `X`, o número de sapatos.
2. A segunda linha contém os tamanhos de todos os sapatos da loja, separados por espaço.
3. A terceira linha contém `N`, o número de clientes.
4. Cada uma das próximas `N` linhas contém o tamanho desejado pelo cliente e `x_i`, o preço do sapato, separados por espaço.

### Restrições

- `0 < X < 10³`
- `0 < N ≤ 10³`
- `20 < x_i < 100`
- `2 < tamanho do sapato < 20`

### Formato da saída

Imprima o total de dinheiro ganho por Raghu.

## O que o exercício quer

Você controla o estoque da loja. Os clientes chegam em ordem, um por vez:

- **Tem o tamanho pedido?** A venda acontece: o dinheiro entra e o estoque daquele tamanho diminui em 1.
- **Não tem, ou já acabou?** O cliente vai embora e nada muda.

No fim, imprima só o total, sem nenhum texto junto.

## Exemplo

Entrada (também está em `exemplo.txt`):

```
10
2 3 4 5 6 8 7 6 5 18
6
6 55
6 45
6 55
4 40
18 60
10 50
```

| Cliente | Tamanho | Preço | O que acontece | Total |
|---|---|---|---|---|
| 1 | 6 | 55 | Vende (havia 2, sobra 1) | 55 |
| 2 | 6 | 45 | Vende (sobra 0) | 100 |
| 3 | 6 | 55 | Acabou o tamanho 6 | 100 |
| 4 | 4 | 40 | Vende | 140 |
| 5 | 18 | 60 | Vende | 200 |
| 6 | 10 | 50 | Nunca teve tamanho 10 | 200 |

Saída:

```
200
```

## A ferramenta: `Counter`

O código do enunciado usa Python 2 (`print` sem parênteses). Em Python 3 fica assim:

```python
from collections import Counter

frutas = Counter(["uva", "kiwi", "uva"])
print(frutas)           # Counter({'uva': 2, 'kiwi': 1})
print(frutas["uva"])    # 2
print(frutas["manga"])  # 0 (não dá erro, diferente de um dicionário comum)
frutas["uva"] -= 1      # agora sobra 1 uva
```

## Vocabulário

| Inglês | Português |
|---|---|
| shoe size | tamanho do sapato |
| shop owner | dono da loja |
| customer | cliente |
| willing to pay | disposto a pagar |
| desired | desejado |
| amount of money | quantia de dinheiro |
| earned | ganhou |
| space separated | separados por espaço |
| no longer available | não está mais disponível |

## Como testar

Dentro desta pasta:

```bash
python3 solucao.py < exemplo.txt
```

Deve aparecer `200`.
