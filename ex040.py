#Média aritimética (para praticar elif) 

pnota = float(input('Informe a primeira nota do aluno: '))
snota = float(input('Informe a segunda nota do aluno: '))
media = (pnota + snota) / 2 

if media < 5:
    print(f'A média do aluno foi {media:.1f} e o aluno foi reprovado.')
elif 5 < media < 6.9:
    print(f'A média do aluno foi {media:.1f} e o aluno vai ficar em recuperação.')
elif media > 7:
    print(f'A média do aluno foi {media:.1f} e o aluno foi aprovado! ')
else:
    print('O resultado que você digitou foi inválido.')
print('---------- FIM DO PROGRAMA ---------- ')