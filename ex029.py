v = float(input('Digite a velocidade que o veículo ultrapassou o sensor, em km/h: '))
if v > 80:
    print('O portador do veículo receberá uma multa no valor de {} reais.'.format((v-80))*7)
else:
    print('O veículo passou no radar na velocidade ideal e o portador não receberá multa! ')
print('Fim do programa!')