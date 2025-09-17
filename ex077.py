#Contando vogais em tupla
palavra = ('aprender', 'programar', 'linguagem', 'python', 'palmeiras', 'flamengo', 'cruzeiro')
for p in palavra:
    print(f'\nNa palavra {p.upper()} temos ', end= '')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end=' ')
print('=' * 40)
print(f'{'FIM DO PROGRAMA':^40}')
print('=' * 40)