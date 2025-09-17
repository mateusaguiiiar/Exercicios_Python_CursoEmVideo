#Conversor de bases numéricas

numeroint = int(input('Digite um número inteiro: '))
print("\nEscolha a base para conversão:")
print("[1] para BINÁRIO")
print("[2] para OCTAL")
print("[3] para HEXADECIMAL")

basedeconv = int(input('Escolha qual será a base de conversão: '))

if basedeconv == 1:
    print(f'O número inteiro em binário é {bin(numeroint)[2:]}')
elif basedeconv == 2:
    print(f'O número inteiro convertido em octal é {oct(numeroint)[2:]}')
elif basedeconv == 3:
    print(f'O número inteiro convertido em hexadecimal é {hex(numeroint)[2:]}')
else:
    print('A base de conversão que você digitou é inválida')
print('FIM DO PROGRAMA')
