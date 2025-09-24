import random

# Definindo o número secreto, as tentativas e a pontuação inicial
numero_secreto = random.randint(1, 100)
tentativas = 5
pontos = 100
chute = 0

print(f"Olá! O computador pensou em um número entre 1 e 100.")
print(f"Você tem {tentativas} tentativas para adivinhar!")

# Loop principal do jogo
while chute != numero_secreto and tentativas > 0:
    chute = int(input("Qual é o seu chute? "))
    
    # Se o jogador acertou
    if chute == numero_secreto:
        print("Parabéns! Você acertou!")
        print(f"Você fez {pontos} pontos!")
    # Se o jogador errou, damos uma dica e diminuímos as tentativas
    elif chute > numero_secreto:
        print("O número secreto é menor. Tente novamente!")
        pontos_perdidos = abs(chute - numero_secreto)
        pontos -= pontos_perdidos
        tentativas -= 1
        print(f"Você ainda tem {tentativas} tentativas.")
    else: # chute é menor que o numero_secreto
        print("O número secreto é maior. Tente novamente!")
        pontos_perdidos = abs(chute - numero_secreto)
        pontos -= pontos_perdidos
        tentativas -= 1
        print(f"Você ainda tem {tentativas} tentativas.")

# Se o jogador perdeu (saiu do loop porque as tentativas acabaram)
if chute != numero_secreto:
    print("Suas tentativas acabaram! Game Over.")
    print(f"O número secreto era {numero_secreto}.")
    print(f"Sua pontuação final foi: {pontos}")