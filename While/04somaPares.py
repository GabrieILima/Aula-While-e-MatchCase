def somaPares():
    numeroMaximo = int(input("Digite um número: "))

    soma = 0

    while numeroMaximo >= 0:
        if numeroMaximo % 2 == 0:      
            soma += numeroMaximo
            numeroMaximo -= 1     
        else:
            numeroMaximo -= 1
    return soma

soma_total = somaPares()
print(f"Soma atual dos pares: {soma_total}")