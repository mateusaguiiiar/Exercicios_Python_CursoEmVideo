#Soma Ímpares Múltiplos de Três

soma = 0
for números in range(1, 501):
    if números % 2 != 0 and números % 3 == 0:
        soma += números

print(f'A soma de todos os números ímpares que são múltiplios de três no intervalo de 1 a 500 é {soma}.')
print('\n---------- FIM DO PROGRAMA ---------- ')