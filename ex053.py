#Detector de Polindromo
print('---------- Detector de Políndromo ---------- \n')
frase = input('Digite uma frase qualquer, sem acentos: ').replace(' ','').lower()
inversa = '' 
for i in range(len(frase) - 1, -1, -1):
    inversa += frase[i]
    if inversa == frase:
        print('A frase que você digitou é um políndromo!')
    else:
        print('A frase que você digitou não é um políndromo.')
print('\n---------- FIM DO PROGRAMA ---------- ')
