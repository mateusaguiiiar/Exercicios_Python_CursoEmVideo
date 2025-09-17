print('----- PREÇO DA PASSAGEM ----- ')

d = float(input('Digite a distância percorrida durante a viagem, em KM: '))
if d <= 200:
    print('O valor da passagem é {} reais.'.format(d*0.50))
else:
    print('O valor da passagem é {} reais. '.format(d*0.45))
print('Fim do programa.')