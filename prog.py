quantidade = int(input('Quantos nomes deseja cadastrar? '))
nomes = []

for i in range(quantidade):
    nome = input('Digite um nome: ')
    nomes.append(nome)

print('Nomes cadastrados:')
for nome in nomes:
    print(nome)

while True:
    sair = input('Quer sair? (s/n): ')
    sair = sair.lower()
    if sair == 's':
        print('Saindo do programa...')
        break
