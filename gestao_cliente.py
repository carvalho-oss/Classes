from dataclasses import dataclass
import os
os.system('CLS')

# ONDE OS DADOS SERÃO SALVOS.
ARQUIVO = 'gestao_clientes.csv'

@dataclass
class Clientes:
    nome: str
    email: str
    telefone: str

# FUNÇÃO PARAV SALVAR OD DADOS DOS CLIENTES NO ARQUIVO GESTAO_CLIENTES.CSV.
def salvar_cliente():
    print('\n== CADASTRAR CLIENTE ==')
    try:
        cadastar = Clientes(
        nome=input('Digite seu nome: '),
        email=input('Digite seu email: '),
        telefone=input('Digite seu telefone: ')
    )
    except ValueError:
        print('ALGUM DADO INFORMADO NÃO ESTÁ CORRETO, TENTE NOVAMENTE')

    with open(ARQUIVO, 'a') as arquivo_clientes:
        arquivo_clientes.write(f'{cadastar.nome}, {cadastar.email}, {cadastar.telefone}')
        print('CLIENTE CADASTRADO COM SUCESSO!')

# FUNÇÃO PARA ACESSAR OS DADOS DE TODOS OS CLIENTES ARQUIVO GESTAO_CLIENTES.CSV
def mostrar_todos_clientes():
    print('\n== TODOS OS CLIENTES ==')
    lista_clientes =[]
    with open (ARQUIVO, 'r') as arquivo_cliente:
        for linha in arquivo_cliente:
            nome, email , telefone = linha.strip().split(',')
            lista_clientes.append(Clientes(nome, email, telefone))
    for cliente in lista_clientes:
        print(f'Nome: {cliente.nome}')
        print(f'Email: {cliente.email}')
        print(f'Telefone: {cliente.telefone}')
        print('===================================')
# MENU DO PROGRAMA.
while True:
    print('''
=== GESTÃO DE CLIENTES ==
1- CADASTRAR CLIENTE
2- EXIBIR TODOS OS CLIENTES
3- SAIR
''')
    try:
        opcao= int(input(' Digite a opção desejada: '))
    except ValueError:
        print('Formato errado de resposta, tente novamente...')
    print()
    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_todos_clientes()
        case 3:
            exit()
        case _:

            print('opção inválida, tente novamente!')
    input('PRESSIONE UMA TECLA PARA CONTINUAR...')
    os.system('cls')
