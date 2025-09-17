print('----- QUAL NÚMERO É O MAIOR E O MENOR ----- ')

n1 = float(input('Digite o primeiro número: '))
n2 = float(input('Digite o segundo número: '))
n3 = float(input('Digite o terceiro número: '))

if n1 > n2 and n1 > n3:
    print ('O número {} é o maior de todos.'.format(n1))

if n2 > n1 and n2 > n3:
    print ('O número {} é o maior de todos.'.format(n2))

if n3 > n1 and n3 > n2:
    print('O número {} é o maior de todos.'.format(n3))

if n1 < n2 and n1 < n3:
    print ('O número {} é o menor de todos.'.format(n1))

if n2 < n1 and n2 < n3:
    print ('O número {} é o menor de todos.'.format(n2))

if n3 < n1 and n3 < n2:
    print ('O número {} é o menor de todos.'.format(n3))

print('Fim do programa')
