import math
a = float(input('Digite o valor de um ângulo qualquer,em graus, por favor '))
sena= math.sin(math.radians(a))
cosa= math.cos(math.radians(a))
tana= math.tan(math.radians(a))
print('O seno do ângulo é {:.2f}, o cosseno é {:.2f} e a tangente é {:.2f} '.format(sena, cosa, tana))
