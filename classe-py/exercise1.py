from dataclasses import dataclass
import os

os.system("cls")


@dataclass
class Fornecedor:
    nome: str
    email: str
    telefone: str
    endereco: str


QUANTIDADE_FORNECEDOR = 3
lista_fornecedores = []

for i in range(QUANTIDADE_FORNECEDOR):
    novo_fornecedor = Fornecedor(
        nome=input("Digite seu nome: "),
        email=input("Digite seu email: "),
        telefone=input("Digite seu Telefone: "),
        endereco=input("Digite seu endereço: "),
    )
    lista_fornecedores.append(novo_fornecedor)

# Salvando em um arquivo CSV.
arquivo = "dados_fornecedores.csv"
with open(arquivo, "a") as arquivo_fornecedores:
    for fornecedor in lista_fornecedores:
        arquivo_fornecedores.write(
            f"{fornecedor.nome},{fornecedor.email},{fornecedor.telefone},{fornecedor.endereco}\n"
        )

print("Fornecedor salvo com sucesso!\n")
