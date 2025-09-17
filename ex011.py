L = float(input('Informe a largura da parede, em metros '))
A = float(input('Informe a altura da parede, em metros '))
Area = L * A
T = Area * 2
print ('A área da parede é {:.2f} metros e serão necessários {} litros de tinta para pinta-lá, levando em consideração que cada litro da tinta pinta 2 metros quadrados. '.format (Area, T))
