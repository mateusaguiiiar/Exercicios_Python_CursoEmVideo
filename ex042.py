#Analisando triângulos v2.0

print('---------- É UM TRIÂNGULO OU NÃO? ----------')
m1 = float(input('Digite a medida da primeira reta: '))
m2 = float(input('Digite a medida da segunda reta: '))
m3 = float(input('Digite a medida da terceira reta: '))

if (m1 + m2 > m3) and (m2 + m3 > m1) and (m1 + m3 > m2):
    print('As retas podem formar um triângulo!')
    if m1 == m2 == m3:
        print('O triângulo é equilátero')
    elif (m1 == m2) or (m1 == m3) or (m2 == m3):
        print('O triângulo é isósceles')
    else:
        print('O triângulo é escaleno')
else:
    print('As retas não podem formar um triãngulo.')

print('---------- FIM DO PROGRAMA ---------- ')