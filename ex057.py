#Validação de Dados 
print('---------- Validação de Dados ---------- \n')
sexo = str(input('Digite o sexo (M/F): ')).strip().upper() 
while sexo not in ['M', 'F']:
    sexo = str(input('Valor inválido! Digite apenas M ou F: ')).strip().upper() 
print(f'Sexo {sexo} registrado com sucesso!')
print('\n---------- FIM DO PROGRAMA ---------- ')

