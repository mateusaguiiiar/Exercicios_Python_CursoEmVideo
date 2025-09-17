#Dividindo valores em várias listas
#Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente. Ao final, mostre o conteúdo das três listas geradas.
lista = []
listapares = []
listaimpares = []
while True:
    n = int(input('Digite um valor inteiro: '))
    lista.append(n)
    if n % 2 == 0:
        listapares.append(n) 
    else:
        listaimpares.append(n)
    r = str(input('Quer continuar digitando valores? [S/N] ')).strip().upper()[0]
    if r in 'N':
        break 
print(f'Você digitou os valores {lista}')
print(f'O valores pares foram {listapares}.')
print(f'Os valores ímpares foram {listaimpares}.')
print('=' * 40)
print(f'{'FIM DO PROGRAMA':^40}')
print('=' * 40)