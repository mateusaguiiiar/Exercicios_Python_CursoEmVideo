#Prograssão Aritmética 
print('---------- 10 PRIMEIROS TERMOS DA PA ---------- \n')
ptermo = float(input('Digite o primeiro termo da progressão aritmética: '))
razao = float(input('Digite a razão da progressão aritmética: '))
print("\nOs 10 primeiros termos da PA são:")

for i in range(10):
    termo = ptermo + i * razao
    print(termo, end='   ')

print('\n---------- FIM DO PROGRAMA ---------- ')