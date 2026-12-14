import random

print("🎮 JOGO DE ADIVINHAÇÃO")
print("Estou pensando em um número de 1 a 100!")

numero_secreto = random.randint(1, 100)
tentativas = 0

while True:
    try:
        palpite = int(input("\nDigite seu palpite: "))
        tentativas += 1

        if palpite < numero_secreto:
            print("📈 Tente um número maior!")
        elif palpite > numero_secreto:
            print("📉 Tente um número menor!")
        else:
            print(f"\n🎉 Parabéns! Você acertou!")
            print(f"Você precisou de {tentativas} tentativas.")
            break

    except ValueError:
        print("Digite apenas números!")                                                                                                             