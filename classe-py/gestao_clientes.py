from dataclasses import dataclass
import os

os.system("cls")

# ONDE OS DADOS SERÃO SALVOS
ARQUIVO = "gestao_clientes.csv"


@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str


# FUNÇÃO PARA SALVAR OS DADOS DO CLIENTE NO ARQUIVO
def salvar_cliente():
    print("\n== CADASTRAR CLIENTE ==")
    try:
        cadastrar = Cliente(
            nome=input("Digite seu nome: "),
            email=input("Digite seu email: "),
            telefone=input("Digite seu Telefone: "),
        )

        with open(ARQUIVO, "a", encoding="utf-8") as arquivos_clientes:
            arquivos_clientes.write(
                f"{cadastrar.nome},{cadastrar.email},{cadastrar.telefone}\n"
            )
        print("Cliente cadastrado com sucesso!")

    except ValueError:
        print("Algum dado informado não está correto, tente novamente!")


# FUNÇÃO PARA ACESSAR OS DADOS DO CLIENTE NO ARQUIVO
def mostrar_todos_clientes():
    try:
        print("\n== TODOS OS CLIENTES ==")
        lista_clientes = []

        with open(ARQUIVO, "r", encoding="utf-8") as arquivo_clientes:
            for linha in arquivo_clientes:
                nome, email, telefone = linha.strip().split(",")
                lista_clientes.append(Cliente(nome, email, telefone))

        for cliente in lista_clientes:
            print(f"Nome: {cliente.nome}")
            print(f"Email: {cliente.email}")
            print(f"Telefone: {cliente.telefone}")
            print("========================")

    except FileNotFoundError:
        print("Arquivo não encontrado!")


# MENU DO PROGRAMA
while True:
    print("""
    === GESTÃO DE CLIENTES ===
    1 - CADASTRAR CLIENTES
    2 - EXIBIR TODOS OS CLIENTES
    3 - SAIR
    """)
    try:
        opcao = int(input("Digite a opção desejada: "))
        match opcao:
            case 1:
                salvar_cliente()
            case 2:
                mostrar_todos_clientes()
            case 3:
                break
            case _:
                print("Opção inválida, tente novamente!")
    except ValueError:
        print("Digite apenas números!")

    input("Pressione uma tecla para continuar.....")
    os.system("cls")
