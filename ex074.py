#Maior e menor valor em uma Tupla
from random import randint

numeros = (randint(1, 100), randint(1, 100), randint(1, 100),
           randint(1, 100), randint(1, 100))

print('=' * 40)
print(f'{"NÚMEROS GERADOS":^40}')
print('=' * 40)

print('Números sorteados:', end=' ')
for num in numeros:
    print(num, end=' ')

print(f'\n\nO menor número sorteado foi: {min(numeros)}')
print(f'O maior número sorteado foi: {max(numeros)}')

print('=' * 40)
print(f'{'FIM DO PROGRAMA':^40}')
print('=' * 40)