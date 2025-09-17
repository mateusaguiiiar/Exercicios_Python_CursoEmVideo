km = int(input('Informe qual a distância percorrida pelo carro alugado, em kilômetros. '))
d = float(input('Informe a quantidade de dias que o carro está alugado. '))

vkm= km * 0.15
vd= d * 60
vt= vkm + vd

print ('O valor total a se pagar pelo aluguel do carro é de {:.2f} reais. '.format(vt))