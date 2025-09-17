#Tuplas com Times de Futebol
times = ('Palmeiras', 'Flamengo', 'Cruzeiro', 'Red Bull Bragantino', 'Ceará',
    'Bahia', 'Fluminense', 'Corinthians', 'Atlético-MG', 'Botafogo',
    'São Paulo', 'Mirassol', 'Vasco da Gama', 'Fortaleza', 'Internacional',
    'Vitória', 'Grêmio', 'Juventude', 'Santos', 'Sport')

print('=' * 40)
print(f'{"CLASSIFICAÇÃO BRASILEIRÃO 2025":^40}')
print('=' * 40)

print('\nA) Os 5 primeiros colocados:')
for pos, time in enumerate(times[:5], start=1):
    print(f'{pos}º - {time}')

print('\nB) Os 4 últimos colocados:')
for pos, time in enumerate(times[-4:], start=17):
    print(f'{pos}º - {time}')

print('\nC) Times em ordem alfabética:')
for time in sorted(times):
    print(time)

posicao_fortaleza = times.index('Fortaleza') + 1
print(f'\nD) O Fortaleza está na {posicao_fortaleza}ª posição.')

print('=' * 40)
print(f'{"FIM DO PROGRAMA":^40}')
print('=' * 40)