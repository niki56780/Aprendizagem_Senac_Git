#3 – Controle de Estoque
#Crie uma classe Produto com os atributos:
#Nome
#Preco
#Quantidade
#Requisitos:
#Utilize encapsulamento nos atributos preço e quantidade.
#Não permita preços negativos.
#Não permita quantidades negativas.
#Crie métodos para adicionar e remover unidades do estoque.
#Crie um método para exibir os dados do produto.

class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome

        if preco >= 0:
            self.__preco = preco
        else:
            self.__preco <= 0
            print("O preço não pode ser negativo.")

        if quantidade >= 0:
            self.__quantidade = quantidade
        else:
            self.__quantidade = 0
            print("a quantidade ta negativa, compre mais.")

    # Método para adicionar unidades
    def adicionar(self, unidades):
        if unidades > 0:
            self.__quantidade += unidades
            print("Produtos adicionados com sucesso!")
        else:
            print("A quantidade deve ser positiva.")

    # Método para remover unidades
    def remover(self, unidades):
        if unidades > self.__quantidade:
            print("Estoque insuficiente!")
        elif unidades > 0:
            self.__quantidade -= unidades
            print("Produtos removidos com sucesso!")
        else:
            print("A quantidade deve ser positiva.")

    # Método para exibir os dados
    def exibir_dados(self):
        print("Nome:", self.nome)
        print("Preço:", self.__preco)
        print("Quantidade:", self.__quantidade)


# Criando um produto
produto1 = Produto("Notebook", 2500, 10)

# Exibindo os dados iniciais
produto1.exibir_dados()

# Adicionando produtos
produto1.adicionar(5)

# Removendo produtos
produto1.remover(3)

# Exibindo os dados atualizados
print("\nDados atualizados:")
produto1.exibir_dados()
