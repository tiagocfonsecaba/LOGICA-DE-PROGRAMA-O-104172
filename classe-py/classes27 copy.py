from dataclasses import dataclass
import os

os.system("cls")


@dataclass
class Fornecedor:
    nome: str
    email:str
    telefone:str
    endereco:str


lista_fornecedores = []

arquivo = "dados_fornecedores.csv"
with open(arquivo, "r" ) as arquivo_fornecedores:
    for  linha  in arquivo_fornecedores:
        nome,email,telefone,endereco = linha.strip().split(",")
        lista_fornecedores.append( Fornecedor (
            nome=nome,email=email,telefone=telefone,endereco=endereco)
        )

print("EXIBINDO DADOS DOS CLIENTES\n")
for fornecedor in lista_fornecedores:

    print(f'Nome: {fornecedor.nome}')
    print(f"Idade: {fornecedor.email}")
    print(f"Altura: {fornecedor.telefone}")
    print(f"Endereço: {fornecedor.endereco}")
    print("=============================")
