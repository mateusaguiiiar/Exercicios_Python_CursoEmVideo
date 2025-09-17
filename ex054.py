#Grupo da Maioridade
print('---------- Programa da Maioridade ---------- \n')
from datetime import date 
anoatual = date.today().year
maiores = 0
menores = 0  
for i in range(7):
    anonasc = int(input(f'Informe em que ano a {i+1}º nasceu: '))
    idade = anoatual - anonasc
    
    if idade >= 18:
        maiores += 1
    else:
        menores += 1
print(f'\nAo todo tivemos {maiores} pessoas maior(es) de idade e {menores} pessoas menor(es) de idade.')
print('\n---------- FIM DO PROGRAMA ---------- ')