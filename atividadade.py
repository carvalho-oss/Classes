from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class clientes:
    nome : str
    idade: int
    altura : float

    QUANTIDADE_CLIENTES = 2

    lista_clientes = []


for i in range(QUANTIDADE_CLIENTES):
    novo_cliente = clientes(
        nome= input('Digite seu Nome: '),
        idade= int(input('Digite sua Idade: ')),
        altura= float(input('Digite sua Altura: '))

    )
    lista_clientes.append(novo_cliente)

    #SALVANDO EM UM ARQUIVO.
    arquivo = 'dados_clientes.cvs'
    with open(arquivo, 'a') as arquvo_cliente:
        for cliente in lista_clientes:
            arquivo_cliente.write(f'{cliente.nome}, {cliente.idade}, {cliente.altura}\n')
        print('Cliente salvo com Sucesso! \n')