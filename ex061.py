#Prograssão aritmética v2.0
print('---------- 10 PRIMEIROS TERMOS DA PA ---------- \n')
primeiro = int(input('Digite o primeiro termo da PA: '))
razao = int(input('Digite a razão da PA: '))
termo = primeiro 
cont = 1
while cont <= 10:
    print(f'{termo} -> ', end= '')
    termo += razao
    cont += 1
print('\n---------- FIM DO PROGRAMA ---------- ')