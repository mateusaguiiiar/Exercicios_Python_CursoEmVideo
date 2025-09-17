#Maior e Menor da Sequência
print('---------- Maior e Menor Peso ---------- \n')
maior = 0
menor = 0
for i in range (1, 6):
    peso = float(input(f'Digite o peso da {i}º pessoa, em kilograma: ')) 
  
    if i == 1:
        maior = menor = peso  
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso

print(f"\nO maior peso lido foi: {maior} kg")
print(f"O menor peso lido foi: {menor} kg")
print('\n---------- FIM DO PROGRAMA ---------- ')