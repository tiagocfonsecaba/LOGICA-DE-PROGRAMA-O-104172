import os
from dataclasses import dataclass

os.system("cls")


@dataclass
class Cliente:
    # Nome da variavel: tipo da variavel
    nome: str
    idade: int
    telefone: str
    endereco: str

    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")
        print(f"Telefone: {self.telefone}")
        print(f"Endereço: {self.endereco}")
        print("=" * 30)

    def nome_idade(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")
        print("=" * 30)

    def nome_telefone(self):
        print(f"Nome: {self.nome}")
        print(f"Telefone: {self.telefone}")
        print("=" * 30)


lista_clientes = []

# Solicitando dados de dois clientes
for i in range(2):
    dados_do_cliente = Cliente(
        nome=input("Digite seu nome: "),
        idade=int(input("Digite sua idade: ")),
        telefone=input("Digite seu telefone: "),
        endereco=input("Digite o seu endereço: "),
    )
    lista_clientes.append(dados_do_cliente)

print("\nEXIBINDO DADOS")
for cliente in lista_clientes:
    cliente.mostrar_dados()

print("\nEXIBINDO NOME E IDADE")
for cliente in lista_clientes:
    cliente.nome_idade()

print("\nEXIBINDO NOME E TELEFONE")
for cliente in lista_clientes:
    cliente.nome_telefone()
