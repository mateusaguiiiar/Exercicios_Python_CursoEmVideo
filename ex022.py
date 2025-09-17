nome = str(input('Digite seu nome completo, por favor '))
nctlma = nome.upper()
nctlmi = nome.lower()
nse = nome.replace(' ',' ')
cnse = len(nse)
partesnome = nome.split()
primeironome = partesnome [0]
cprimeironome = len(primeironome)

print ('''O nome com todas as letras maiúsculas é {}, o nome com todas as letras minúsculas é {}, a quantidade de letras
ao todo, sem considerar os espaços é {} e a quantidade de letras do primeiro nome é {}'''.format(nctlma, nctlmi, cnse, cprimeironome))