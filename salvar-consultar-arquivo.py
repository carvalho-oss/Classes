from dataclasses import dataclass
import os
os.system('cls')

ARQUIVO = 'dados_clientes.csv'
QUANTIDADE_CLIENTES = 2
lista_clientes = []

@dataclass
class Clientes:
    nome = str
    idade = int
    altura = float

    arquivo = 'dados_clientes.csv'
    with open(arquivo, "a") as arquivo_clientes:
        arquivo_clientes.write(f'{cliente.nome},{cliente.idade},{cliente.altura}\n')
        print('cliente salvo com SUCESSO! \n')

def ler_dados_clientes():
    #Lendo um arquivo.
    lista_clientes.clear()
    with open(ARQUIVO, 'r') as arquivo_clientes:
        for linha in arquivo_clientes:
            nome, idade, altura = linha.strip().split(',')
            lista_clientes.append(Clientes(
            nome=nome, idade=int(idade), altura=float(altura)
            ))

    print('\nEXIBINDO DADOS DOS CLIENTES: ')
    for cliente in lista_clientes:
        print(f'Nome: {cliente.nome}')
        print(f'Idade: {cliente.idade}')
        print(f'Altura: {cliente.altura}')
        print('============================')

novo_clinte = Clientes(
    nome = input('Digite seu nome: '),
    idade = int( input('Digite sua idade: ')),
    altura = float(input('Digite sua altura: '))
    )
lista_clientes.append(novo_clinte)
ler_dados_clientes()