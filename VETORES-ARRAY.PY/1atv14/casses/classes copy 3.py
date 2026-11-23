import os
from dataclasses import dataclass
os.system("cls")


@dataclass
class Cliente:
  # Nome da variavel: tipo da variavel (use dois pontos ':', não '=')
  nome: str
  idade: int
  altura:int
  peso:float

lista_clientes =[]

# Solicitando dados de um cliente
for i in range (2):
  dados_do_cliente = Cliente(
    nome = input("Digite seu nome: "),
    idade =int(input("Digite sua idade: ")),
    altura=int(input("Digite sua altura em CM: ")),
    peso=float(input("Digite o seu peso: "))
  )
  lista_clientes.append(dados_do_cliente)

print("\nEXIBINDO DADOS")
# Acesse os atributos específicos usando ponto (.nome e .idade)
for cliente in lista_clientes:

  print(f"Nome: {cliente.nome}")
  print(f"Idade: {cliente.idade}")
  print(f"Altura: {cliente.altura}")
  print(f"Peso: {cliente.peso}")

  print(f"="*15)

