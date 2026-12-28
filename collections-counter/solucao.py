from collections import Counter

numero_de_sapatos = int(input())
tamanho_dos_sapatos = list(map(int, input().split()))
numero_de_clientes = int(input())

tamanho_disponivel = Counter(tamanho_dos_sapatos)

preco_total = 0

for _ in range(numero_de_clientes):
    tamanho, preco = map(int, input().split())

    if tamanho_disponivel[tamanho] > 0:
        tamanho_disponivel[tamanho] -= 1
        preco_total += preco

print(preco_total)