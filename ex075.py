#Análise de dados em uma Tupla

print('=' * 40)
print(f'{"NÚMEROS GERADOS":^40}')
print('=' * 40)

valores = (int(input('Digite o 1º valor: ')),
           int(input('Digite o 2º valor: ')),
           int(input('Digite o 3º valor: ')),
           int(input('Digite o 4º valor: ')))

qtd_nove = valores.count(9)
print(f'\nO valor 9 apareceu {qtd_nove} vez(es).')

if 3 in valores:
    posicao_tres = valores.index(3) + 1  
    print(f'O valor 3 apareceu pela primeira vez na {posicao_tres}ª posição.')
else:
    print('O valor 3 não foi digitado.')

pares = [num for num in valores if num % 2 == 0]
print(f'Os números pares digitados foram: {pares}')

print('=' * 40)
print(f'{'FIM DO PROGRAMA':^40}')
print('=' * 40)