#Índice de massa corporal 

print('---------- ÍNDICE DE MASSA CORPORAL ---------- ')

massa = float(input('Informe seu peso em kilogramas: '))
altura = float(input('Informe sua altura em metros: '))
imc = massa / altura ** 2 

if imc < 18.5:
    print('Você está abaixo do peso.')
elif 18.5 <= imc < 25:
    print('Você está no peso ideal.')
elif 25 <= imc < 30:
    print('Você está com sobrepeso.')
elif 30 <= imc < 40:
    print('Você está com obesidade.')
elif imc >= 40:
    print('Você está com obesidade mórbida.')

print('---------- FIM DO PROGRAMA ---------- ')

