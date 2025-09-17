#Vários Números Com Flag
print('---------- VÁRIOS NÚMEROS COM FLAG ---------- \n')
soma = cont = 0
while True:
    n = int(input('Digite um número inteiro, (digite 999 para parar o programa): '))
    if n == 999:
        break
    cont += 1
    soma += n 
print(f'A soma dos {cont} números digitados é igual a {soma}.')
print('\n---------- FIM DO PROGRAMA ---------- ')