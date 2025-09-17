#Game: Pedra, papel ou tesoura
 
print('---------- PEDRA, PAPEL OU TESOURA ---------- ')
from random import choice
pptusuario = str(input('Você escolhe pedra, papel ou tesoura? ')).lower().strip()
ppt = ['pedra', 'papel', 'tesoura']
pptcomputador = choice(ppt)
if pptusuario == pptcomputador:
    print('Deu empate.')
elif (pptusuario == 'pedra' and pptcomputador == 'tesoura') or \
    (pptusuario == 'papel' and pptcomputador == 'pedra') or \
    (pptusuario == 'tesoura' and pptcomputador == 'papel'):
    print('Parabéns! Você venceu.')
elif (pptusuario == 'pedra' and pptcomputador == 'papel') or \
    (pptusuario == 'papel' and pptcomputador == 'tesoura') or \
    (pptusuario == 'tesoura' and pptcomputador == 'pedra'):
    print('Você perdeu.')
else:
    print('O que você digitou está inválido.')

print('---------- FIM DO PROGRAMA ---------- ')