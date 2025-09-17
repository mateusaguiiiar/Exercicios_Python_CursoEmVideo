import random
npp = int(input('O programa pensará um número inteiro de 0 a 5, adivinhe qual é: '))
npc = random.randint(0, 5)
if npp == npc:
    print('Parabéns, você acertou! ')
else:
    print('Infelizmente você errou ' )
print('Fim do programa ')