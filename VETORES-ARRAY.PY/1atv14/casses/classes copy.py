import os
from dataclasses import dataclass

os.system("cls")

lista_clientes = []


@dataclass
class Cliente:
  # Nome da variavel: tipo da variavel (use dois pontos ':', não '=')
  nome: str
  telefone:str
  email: str


# Solicitando dados de um cliente
for i in range(3):
  dados_do_cliente = Cliente(
      nome=input("Digite seu nome: "),
      telefone=str(input("Digite seu numero de telefone (APENAS NUMEROS): ")),
      email=input("Digite seu Email: "),
  )
  # Esta linha precisa ter recuo (indentação) para ficar DENTRO do 'for'
  lista_clientes.append(dados_do_cliente)

print("\nEXIBINDO DADOS")
for cliente in lista_clientes:
  print(f"Nome: {cliente.nome}")
  print(f"Telefone: {cliente.telefone}")  # Corrigido de 'Idade' para 'Telefone'
  print(f"E-mail: {cliente.email}")  # Corrigido de 'Altura' para 'E-mail'
  print("=" * 30)
