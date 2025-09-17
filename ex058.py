#Jogo da Adivinhação 2.0
print('---------- Jogo da Advinhação ---------- \n')
import random

npc = random.randint(0, 10)
palpites = 0
acertou = False

print('O programa pensou em um número inteiro de 0 a 10. Advinhe qual é.')

while not acertou:
    npp = int(input('Qual é o seu palpite? '))
    palpites += 1
    if npp == npc:
        acertou = True
        print(f'Parabéns! Você acertou com {palpites} tentativa(s)!')
    else:
        if npc > npp: 
            print('Errado! O número é maior. Tente novamente.')
        elif npc < npp: 
            print('Errado! O número é menor. Tente novamente.')

print('\n---------- FIM DO PROGRAMA ---------- ')