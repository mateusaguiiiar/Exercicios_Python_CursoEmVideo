#Alistamento Militar

from datetime import date
anodenasc = int(input('Informe seu ano de nascimento: '))
anoatual = date.today().year
idade = anoatual - anodenasc

if idade < 18:
    print('Você ainda vai se alistar no exército.')
elif idade == 18:
    print('Você deve se alistar no exército esse ano.')
elif idade > 18:
    print('Você já é alistado ou já passou do tempo de se alistar.')
else:
    print('O valor que você digitou é inválido.')
print('---------- FIM DO PROGRAMA ----------')