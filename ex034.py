print('---------- AUMENTO DE SALÁRIO ----------')

s = float(input('Digite o valor do seu salário mensal, em reais: '))
if s > 1250:
    print('O salário terá um aumento de 10% e ficará {} reais.'.format(s*1.1))
else:
    print('O salário terá um aumento de 15% e ficará {} reais.'.format(s*1.15))
print('Fim do programa.')