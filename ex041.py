#Classificando atletas

from datetime import date
anodenasc = int(input('Informe seu ano de nascimento: '))
anoatual = date.today().year
idade = anoatual - anodenasc

if idade <= 9:
    print('Você faz parte da cartegoria mirim.')
elif idade <= 14:
    print('Você faz parte da cartegoria infantil.')
elif idade <= 19:
    print('Você faz parte da cartegoria júnior.')
elif idade <= 20:
    print('Você faz parte da cartegoria sênior.')
elif idade > 20:
    print('Você faz parte da cartegoria master.')
else:
    print('O ano que você digitou é inválido.')
print('---------- FIM DO PROGRAMA ---------- ')