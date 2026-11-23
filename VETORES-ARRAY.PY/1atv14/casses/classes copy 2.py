import os
from dataclasses import dataclass
os.system("cls")


@dataclass
class Cliente:
  # Nome da variavel: tipo da variavel (use dois pontos ':', não '=')
  nome: str
  idade: int

lista_clientes =[]

# Solicitando dados de um cliente
lista_clientes.append(Cliente(nome="Marta",idade=30))
lista_clientes.append(Cliente(nome="Jose",idade=40))


# Acesse os atributos específicos usando ponto (.nome e .idade)
for cliente in lista_clientes:

  print(f"Nome: {cliente.nome}")
  print(f"Idade: {cliente.idade}")

  print(f"="*15)

