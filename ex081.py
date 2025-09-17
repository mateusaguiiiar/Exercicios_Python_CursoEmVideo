#Extraindo dados de uma lista
valores = [] 
while True:
    valores.append(int(input('Digite um valor: ')))
    resp = str(input('Quer continuar? [S/N] ')).upper().split()[0]
    if resp in 'N':
        break
print(f'\nVocê digitou {len(valores)} valores.')
valores.sort(reverse=True)
print(f'Os valores em ordem decrescente são {valores}')
if 5 in valores: 
    print('O valor 5 faz parte da lista!')
else:
    print('O valor 5 não faz parte da lsita.')
print('=' * 40)
print(f'{'FIM DO PROGRAMA':^40}')
print('=' * 40)