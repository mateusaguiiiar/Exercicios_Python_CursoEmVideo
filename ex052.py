#Números Primos
print('---------- O NÚMERO É PRIMO OU NÃO ---------- \n')
nprimo = int(input('Digite um número inteiro: '))
totaldiv = 0
for i in range(1, nprimo + 1):
    if nprimo % i == 0:
        print('\033[33m', end= '')
        totaldiv += 1
    else:
        print('\n\033[31m', end= '')
    print(f'{i} ', end= '')
print(f'\n\033[mO número {nprimo} foi divisível {totaldiv} vezes. ')
if totaldiv == 2:
    print('Logo, o número que você digitou é primo!')
else:
    print('Logo, o número que você digitou não é primo.')
print('\n---------- FIM DO PROGRAMA ---------- ')
