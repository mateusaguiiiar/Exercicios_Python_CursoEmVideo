#Estatísticas em Produtos
print('---------- ESTATÍSTICAS EM PRODUTOS ---------- \n')
cont = totalg = qtpmil = menor = 0
produtomb = ''
while True:
    print('---------- DADOS DO PRODUTO ---------- \n')
    nome = str(input('Informe o nome do produto: '))
    valor = float(input('Informe o valor do produto, em reais: '))
    cont += 1
    totalg += valor
    if valor > 1000:
        qtpmil += 1
    if cont == 1 or valor < menor:
        menor = valor
        produtomb = nome

    continuar = str(input('Deseja informar mais produtos? [S/N] ')).upper().strip() [0]
    while continuar not in 'SN':
        continuar = str(input('Resposta inválida. Deseja informar mais produtos? [S/N] ')).upper().strip() [0]
    if continuar == 'N':
        break
print(f'''Fim da lista de produtos. Foi(foram) listado(s) {cont} produto(s).
    O total gasto na compra foi de R${totalg:.2f},
    {qtpmil} produto(s) custa(m) mais de mil reais
    e o {produtomb} é o produto mais barato da lista. ''')

print('\n---------- FIM DO PROGRAMA ---------- ')