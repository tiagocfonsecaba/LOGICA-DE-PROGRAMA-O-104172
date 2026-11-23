import os
from dataclasses import dataclass

os.system("cls")

lista_clientes = []


@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str

    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Telefone: {self.telefone}")
        print(f"E-mail: {self.email}")
        print("=" * 30)

    def email_marketing(self):
        print(f"Nome: {self.nome}")
        print(f"E-mail: {self.email}")
        print("=" * 30)

    def whatsapp_marketing(self):
        print(f"Nome: {self.nome}")
        print(f"Telefone: {self.telefone}")
        print("=" * 30)


# Solicitando dados de dois clientes
for i in range(2):
    dados = Cliente(
        nome=input("Digite seu nome: "),
        telefone=input("Digite seu numero de telefone (APENAS NUMEROS): "),
        email=input("Digite seu Email: "),
    )
    lista_clientes.append(dados)

print("\nEXIBINDO DADOS")
for cliente in lista_clientes:
    cliente.mostrar_dados()

print("\nEXIBINDO EMAIL MARKETING")
for cliente in lista_clientes:
    cliente.email_marketing()

print("\nEXIBINDO WHATSAPP MARKETING")
for cliente in lista_clientes:
    cliente.whatsapp_marketing()
