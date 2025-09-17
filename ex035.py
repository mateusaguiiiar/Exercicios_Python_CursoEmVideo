#Analisando triângulos 

print('---------- É UM TRIÂNGULO OU NÃO? ----------')

m1 = float(input('Digite a medida da primeira reta: '))
m2 = float(input('Digite a medida da segunda reta: '))
m3 = float(input('Digite a medida da terceira reta: '))

if (m1 + m2 > m3) and (m2 + m3 > m1) and (m1 + m3 > m2):
    print('As retas podem formar um triângulo!')
else:
    print('As retas não podem formar um triãngulo.')

print('---------- FIM DO PROGRAMA ---------- ')