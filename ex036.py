# Aprovando empréstimo

vc, sc, avp = map (float, input('Informe o valor da casa, o salário do comprador e em quantos anos a casa será paga: ').split())
prestmen = vc / (avp*12)

if prestmen > (sc * 0.3):
    print('O empréstimo foi negado ')
else:
    print('O empréstimo foi aprovado')
