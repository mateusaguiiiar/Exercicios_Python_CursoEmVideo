#Análise de Dados do Grupo
print('---------- ANÁLISE DE DADOS DO GRUPOS ---------- \n')
contu = cont18 = conth = contm20 = 0
while True: 
    print('---------- CADASTRO DE USUÁRIO ---------- \n')
    nome = str(input('Informe o nome do usuário: '))
    idade = int(input('Informe a idade do usuário: '))
    sexo = str(input('Informe o sexo do usuário [M/F]: ')).upper().strip() [0]
    while sexo not in 'MF':
        sexo = str(input('Resposta inválida. Informe o sexo do usuário [M/F]: ')).upper().strip() [0]
    contu += 1 
    if idade >= 18:
        cont18 += 1
    if sexo == 'M':
        conth += 1 
    if sexo == 'F' and idade < 20:
        contm20 += 1
    continuar = str(input('Deseja cadastrar outro usuário? [S/N] ')).upper().strip() [0]
    while continuar not in 'SN':
        continuar = str(input('Resposta inválida. Deseja cadastrar outro usuário? [S/N] ')).upper().strip() [0]
    if continuar == 'N':
        break 
print(f'''Você cadastrou {contu} usuários.
      {cont18} usuário(s) tem mais de 18 anos
      {conth} usuário(s) são do sexo masculino
      {contm20} usuário(s) são do sexo feminino e tem menos de vinte anos.''')
print('\n---------- FIM DO PROGRAMA ---------- ')