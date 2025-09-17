#Tratando Vários Valores 
print('---------- TRATANDO VÁRIOS VALORES ---------- \n')
n = cont = soma = 0 
n= int(input('Digite um número inteiro qualquer: [999 para parar] '))
while n != 999:
    soma += n 
    cont += 1
    n = int(input('Digite um número inteiro qualquer: [999 para parar] '))
print(f'A soma dos {cont} valores que você digitou é igual a {soma}. ')
print('\n---------- FIM DO PROGRAMA ---------- ')