#Maior e Menor Valor
print('---------- Maior e Menor Valor ---------- \n')
r = 'S'
cont = v = maior = menor = soma = média = 0
while r in 'Ss':
    v = int(input('Digite um número inteiro: '))
    cont += 1
    soma += v
    if cont == 1:
        maior = menor = v 
    else:
        if v > maior:
            maior = v
        if v < menor:
            menor = v 
    r = str(input('Quer continuar? [S/N]:')).upper().strip() [0]
média = soma / cont
print(f'Você digitou {cont} números, a média entre eles foi {média}, o maior valor digitado foi {maior} e o menor foi {menor}.')
print('\n---------- FIM DO PROGRAMA ---------- ')