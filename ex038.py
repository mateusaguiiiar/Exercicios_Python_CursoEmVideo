#Comparando números 

numero1 = int(input('Digite um número inteiro: '))
numero2 = int(input('Digite outro número inteiro: '))

if numero1 > numero2:
    print('O primeiro valor digitado é maior.')
elif numero1 < numero2:
    print('O segundo valor digitado é maior.')
elif numero1 == numero2:
    print('Os dois números digitados são iguais.')
else:
    print('Os núemro que você digitou são inválidos.')
print('-------- FIM DO PROGRAMA --------')