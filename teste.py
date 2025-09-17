frase = input("Digite uma frase: ").replace(" ", "").lower()

frase_invertida = ''

for i in range(len(frase) - 1, -1, -1):
    frase_invertida += frase[i]

if frase == frase_invertida:
    print("É um PALÍNDROMO!")
else:
    print("NÃO é um palíndromo.")








