#Valores únicos em uma lista
listan = []
while True:
    n = int(input('Digite um valor inteiro: '))
    if n not in listan:
        listan.append(n)
        print('Valor adicionado com sucesso!')
    else: 
        print('Esse valor já foi adicionado à lista!')
    r = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    if r in 'N':
        break
listan.sort()
print(f'Você digitou os valores {listan}.')
print('\n')
print('=' * 40)
print(f'{'FIM DO PROGRAMA':^40}')
print('=' * 40)