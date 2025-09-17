#Cadastro de Jogador de Futebol
player = {}
matches = [] 
player['name'] = str(input('Nome do jogador: '))
tot = int(input((f'Quantas partidas {player["name"]} jogou? ')))
for c in range (0, tot): 
    matches.append(int(input(f' Quantos gols na partida {c}? ')))
player['goals'] = matches[:]
player['total'] = sum(matches)
print('=' * 30)
print(player)
print('=' * 30)
for k, v in player.items():
    print(f'O campo {k} tem o valor {v}')
print('=' * 30)
print(f'O jogador {player["name"]} jogou {len(player["goals"])} partidas.')
for i, v in enumerate(player['goals']):
    print(f'    => Na partida {i+1}, fez {v} gol(s).')
print(f'Foi um total de {player["total"]} gol(s).')