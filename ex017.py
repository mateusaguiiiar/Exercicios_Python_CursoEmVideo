import math
ca = float(input('Digite o comprimento, em metros, do cateto adjacente do triângulo retângulo '))
co = float(input('Digite agora o comprimento, em metros, do cateto oposto do triângulo '))
h= math.hypot(ca, co)
print ('O comprimento da hipotenusa do triãngulo retângulo é de {:.2f} metros '.format(h))