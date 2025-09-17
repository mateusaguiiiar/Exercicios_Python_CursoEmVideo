#Gerenciador de Pagamentos

print('---------- GERENCIADOR DE PAGAMENTOS ---------- ')
valordoproduto = float(input('Informe o valor do produto: '))
print('\nEscolha a forma de pagamento: ')
print('[1] para à vista (dinheiro ou cheque)')
print('[2] para à vista no cartão')
print('[3] para em até duas vezes no cartão')
print('[4] em três vezes ou mais no cartão')
condpagamento = int(input('Informe a condição de pagamento: '))

if condpagamento == 1:
    print(f'O valor do produto nessa condição é de R${valordoproduto * 0.9:.2f}')
elif condpagamento == 2:
    print(f'O valor do produto nessa condição é de R${valordoproduto * 0.95:.2f}')
elif condpagamento == 3:
    print(f'O valor do produto nessa condição é de R${valordoproduto:.2f}') 
elif condpagamento == 4:
    print(f'O valor do produto nessa condiçao é R${valordoproduto * 1.2:.2f}')
else: 
    print('A forma de pagamento que você selecionou é inválida.')
print('---------- FIM DO PROGRAMA ---------- ')