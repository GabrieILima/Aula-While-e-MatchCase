def contagemIntervalo():

    valorMinimo = int(input("Digite o menor valor do intervalo: "))
    valorMaximo = int(input("Digite o maior valor do intervalo: "))

    cont = valorMinimo

    while cont <= valorMaximo:
        print(f"Mariana conta {cont}")
        if (cont % 2) == 0:
            print(f"{cont} é par")
            cont += 1
        else:
            cont += 1
            
    
contagemIntervalo()