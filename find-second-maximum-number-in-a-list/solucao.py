
n = int(input())
arr = map(int, input().split())

list_arr = list(arr)
list_arr_ordem = sorted(list_arr, reverse=True)
sem_repetidos = list(dict.fromkeys(list_arr_ordem))


print(sem_repetidos[1])







