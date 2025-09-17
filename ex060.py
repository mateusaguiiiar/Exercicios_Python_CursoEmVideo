#Cálculo do Fatorial
print('---------- CÁLCULO DO FATORIAL ---------- \n')
numero = int(input('Digite um número inteiro: '))
contador = numero
fatorial = 1
print(f'Calculando {numero}! = ', end='')
while contador > 0:
    print(f'{contador}', end='')
    print(' x ' if contador > 1 else ' = ', end='')
    fatorial *= contador
    contador -= 1
print(f'{fatorial}')
print('\n---------- FIM DO PROGRAMA ----------')