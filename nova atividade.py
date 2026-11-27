from dataclasses import dataclass
import os
os.system('cls')


@dataclass
class Clientes:
    nome: str
    idade: int
    altura: float

    QUANTIDADE_CLIENTES = 2

    lista_clientes = []

# LENDO UM ARQUIVO.
arquivo = 'dados_clientes.cvs'
with open(arquivo,'r') as arquivo_clientes:
    for linha in arquivo_clientes:
        nome, idade, altura = linha.strip().strip(',')
        lista_clientes.append(Clientes(
            nome=nome, idade=int(idade),altura=float(altura)
        ))

        
print('\nEXINBINDO DADOS DOS CLIENTES: ')
for cliente in lista_clientes:
    print(f'NOME:{cliente.nome}')
    print(f'Idade:{cliente.idade}')
    print(f'Altura:{cliente.altura}')
    print(f'=========================')