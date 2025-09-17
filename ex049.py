#Tabuada V2.0
print('\n---------- TABUADA DE MULTIPLICAÇÃO ---------- ')
numero = int(input('Digite um número qualquer: '))
print(f'Tabuada de multiplicação do número {numero}:')
for i in range(1, 11):
    print(f'{numero} x {i} = {numero * i}')
print('\n---------- FIM DO PROGRAMA ---------- ')