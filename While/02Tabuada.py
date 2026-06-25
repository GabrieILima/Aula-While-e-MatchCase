def tabuada():

    numeroTabuada = int(input("Digite o número que será consultado a tabuada: "))

    
    while numeroTabuada <=10:

        print(f"\nTabuada do número {numeroTabuada}\n")

        cont = 0

        while cont <= 10:
            resultado = numeroTabuada * cont
            print(f"{cont} X {numeroTabuada} = {resultado}")
            cont += 1
        
        numeroTabuada += 1
tabuada()