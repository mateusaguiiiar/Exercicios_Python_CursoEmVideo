#Número por Extenso
print('=' * 30)
print(f'{'NÚMERO POR EXTENSO':^30}')
print('=' * 30)
numeros = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco',
    'seis', 'sete', 'oito', 'nove', 'dez', 'onze',
    'doze', 'treze', 'quatorze', 'quinze', 'dezesseis',
    'dezessete', 'dezoito', 'dezenove', 'vinte')
while True:
    numero = int(input('Digite um número entre 0 e 20: '))
    if 0 <= numero <= 20:
        break
    print('Tente novamente. ', end='')
print(f'Você digitou o número {numeros[numero]}.')

print('=' * 30)
print(f'{'FIM DO PROGRAMA':^30}')
print('=' * 30)