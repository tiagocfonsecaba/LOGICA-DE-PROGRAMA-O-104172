from dataclasses import dataclass
import os
os.system("cls")


# ONDE OS DADOS SERÃO SALVOS
ARQUIVO = "gestao_clientes.csv"

@dataclass
class Cliente:
    nome:str
    email:str
    telefone: str

#FUNÇÃO PARA SALVAR OS DADOS DO CLIENTE NO ARQUIVO GESTAO_CLIENTE.CSV
def salvar_cliente ():
    print("\n== CADASTRAR CLIENTE ==")
    try:

        cadastrar = Cliente(
        nome=input("Digite seu nome: "),
        email=input("Digite seu email: "),
        telefone=input("Digite seu Telefone: ")
    )
    except ValueError:
        print("Algum dado informado não está correto,tente novamente!")

    with open (ARQUIVO,"a")as arquivos_clientes:
        arquivos_clientes.write(f"{cadastrar.nome},{cadastrar.email},{cadastrar.telefone}\n")
    print("Cliente cadastrado com sucesso!")

#FUNÇÃO PARA ACESSAR OS DADOS DO CLIENTE NO ARQUIVO GESTAO_CLIENTE.CSV
def mostrar_todos_clientes():
     try:
        print("\n== TODOS OS CLIENTES ==")
        lista_clientes=[]

    with open (ARQUIVO,"r") as arquivo_clientes:
        for linha in arquivo_clientes:
            nome,email,telefone= linha.strip().split(",")
            lista_clientes.append(Cliente(nome,email,telefone))
        for cliente in lista_clientes:
            print(f"Nome: {cliente.nome}")
            print(f"Email: {cliente.email} ")
            print(f"Telefone: {cliente.telefone}")
            print(f"========================")
    except FileNotFoundError:
    print("Arquino não encontrado! ")




#MENU DO PROGRAMA
while True:
    print('''
    === GESTÂO DE CLIENTES ===
    1 - CADASTRAR CLIENTES
    2 - EXIBIR TODOS OS CLIENTES
    3 - SAIR
    ''')
    opcao = int(input("Digite a opção desejada: "))
    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_todos_clientes()
        case 3:
            exit()
        case _:
            print("Opção invalida tente novamente!")

    input("pressione uma tecla para continuar.....")
    os.system("cls")


