#Soma dos Pares
print('\n---------- SOMA DOS PARES ---------- ')
soma = cont = 0  
for i in range(6):
    numero = int(input(f'Digite o {i+1}º número inteiro: '))
    if numero % 2 == 0:  
        soma += numero  
        cont += 1
print(f'\nA soma  dos {cont} números pares é {soma}.')
print('\n---------- FIM DO PROGRAMA ---------- ')