#Tabuada V3.0
print('---------- TÁBUADA DE MULTIPLICAÇÃO ---------- \n')
while True:
    n = int(input('Digite um número inteiro qualquer, (digite um número negativo para parar o programa): '))
    print(f'Tabuada de multiplicação do número {n}:')
    for i in range(1, 11):
        print(f'{n} x {i} = {n * i}')
    if n < 0:
        break
print('\n---------- FIM DO PROGRAMA ---------- ')