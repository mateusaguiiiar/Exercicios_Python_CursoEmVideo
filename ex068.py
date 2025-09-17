#Jogo do Par ou Ímpar
print('---------- PAR OU ÍMPAR ---------- \n')
from random import randint 
vitórias = 0
while True:
    n = int(input('Digite um número inteiro: '))
    pouip = str(input('Par ou ímpar: [Par/Ímpar]')).strip().lower()
    while pouip not in ['par', 'ímpar']:
        pouip = input("Escolha inválida. Par ou Ímpar? [Par/Ímpar] ").strip().upper()
    
    pouic = randint(0,10)
    soma = n + pouic 
    resultado = 'par' if soma % 2 == 0 else 'ímpar'

    print(f'Você jogou {n} e o computador {pouic}. Total de {soma}. ', end='')
    print('Deu par!' if resultado == 'par' else 'Deu ímpar!')

    if pouip == resultado:
        print('Você venceu!\n')
        vitórias += 1
    else:
        print('Você perdeu!')
        break

print(f'Fim de jogo! Você venceu {vitórias} vez(es).')
print('\n---------- FIM DO PROGRAMA ---------- ')