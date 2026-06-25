import random

def numeroAleatorio():

    minimo = int(input("Digite o menor do número do intervalo: "))
    maximo = int(input("Digite o maior do número do intervalo: "))

    numero_secreto: int = random.randint(minimo, maximo)
    return numero_secreto

def jogar():
    jogar_novamente = "S"
    while jogar_novamente == "S":

        chance = 5
        numero_aleatorio = numeroAleatorio()

       
        while chance > 0:

            palpite = int(input("Digite seu palpite: "))
            
            if palpite == numero_aleatorio:
                print(f"Você acertou! O número secreto era: {numero_aleatorio}")
                break
            else:
                chance -= 1
                print(f"Você errou! Chances restantes: {chance}")
                
        
        if chance == 0:
            print(f"Suas chances acabaram! O número era {numero_aleatorio}.")
                
        
        jogar_novamente = input("Fim de Jogo! Deseja Jogar novamente? (S / N): ").upper()

jogar()