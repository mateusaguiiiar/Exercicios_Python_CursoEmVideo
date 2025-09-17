#Criando um Menu de Opções
print('---------- Criando um Menu de Opções ---------- \n')
pv = float(input('Digite o primeiro valor: ')) 
sv = float(input('Digite o segundo valor: '))
op = 0
while op != 5:
    print('''\nEscolha a operação para ser feita com esses valores:
    [1] para SOMAR
    [2] para MULTIPLICAR
    [3] para SABER O MAIOR
    [4] para NOVOS NÚMEROS
    [5] para SAIR DO PROGRAMA''')
    op = int(input('Digite a operação que você deseja fazer: '))
    if op == 1:
        print(f'A soma de {pv} e {sv} é {pv+sv}.')
    elif op == 2:
        print(f'O produto de {pv} e {sv} é {pv*sv}.')
    elif op == 3:
        if pv > sv: 
            print(f'O primeiro valor que você digitou ({pv}) é o maior.')
        elif sv > pv: 
            print(f'O segundo valor que você digitou ({sv}) é o maior.')
    elif op == 4:
        print('Informe os valores novamente.')
        pv = float(input('Digite o primeiro valor: '))
        sv = float(input('Digite o segundo valor: '))
    elif op == 5:
        print('Finalizando...')
    else:
        print('Opção inválida. Tente novamente.')
    print('=-=' * 10)
print('\n---------- FIM DO PROGRAMA ---------- ')
