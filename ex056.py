#Analisador Completo
print('---------- Analisador Completo ---------- \n')
somaidade = 0 
hmaisvelhonome = ''
hmaisvelhoidade = 0
mmdvinte = 0

for c in range (1,5):
    nome = str(input(f'Digite o nome da {c}º pessoa do grupo: ')).strip()
    idade = int(input(f'Digite a idade da {c}º pessoa do grupo: '))
    sexo = str(input(f'Digite o sexo da {c}º pessoa do grupo (M/F): ')).strip().upper()

    somaidade += idade

    if sexo == 'M':
        if idade > hmaisvelhoidade:
            hmaisvelhoidade = idade 
            hmaisvelhonome = nome 
    elif sexo == 'F':
        if idade < 20:
            mmdvinte += 1 

mediaidade = somaidade / 4

print('\n---------- RESULTADOS FINAIS ---------- ')
print(f'A média de idade do grupo é {mediaidade:.1f} anos.')
print(f'O homem mais velho se chama {hmaisvelhonome} e tem {hmaisvelhoidade} anos de idade.')
print(f'Ao todo há {mmdvinte} mulher(es) maior(es) de vinte anos.')

print('\n---------- FIM DO PROGRAMA ---------- ')