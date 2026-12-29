numero = int(input("Digite um numero:"))

if numero % 2 == 1:
    print('Weird')
else:
    if numero >=2 and numero <= 5:
        print("Not Weird")
    elif numero >= 6 and numero <= 20:
        print('Weird')
    elif numero % 2 == 0 and numero > 20:
        print('Not Weird')