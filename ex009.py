numero = int(input('Digite um número qualquer '))
print(f"Tabuada de multiplicação do {numero}:")
for i in range(1, 11):
    print(f"{numero} + {i} = {numero + i}")
for i in range(1, 11):
    print(f"{numero} - {i} = {numero - i}")
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
for i in range(1, 11):
    print(f"{numero} : {i} = {numero / i}")

