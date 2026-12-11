#13 – Sistema de Loja Virtual
#Desenvolva um sistema de loja virtual.

#Requisitos:
#Crie uma classe Produto com preço e estoque encapsulados.
#Crie métodos para adicionar e remover produtos do estoque.
#Crie uma classe abstrata MetodoPagamento.
#Crie um método abstrato pagar().
#Implemente as classes CartaoCredito, Pix e Boleto.
#Crie uma classe Compra que utilize os métodos de pagamento.

from abc import ABC, abstractmethod


# Classe Produto
class Produto:

    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.__preco = preco
        self.__estoque = estoque

    def consultar_preco(self):
        return self.__preco

    
    def consultar_estoque(self):
        return self.__estoque

    def adicionar_estoque(self, quantidade):
        if quantidade > 0:
            self.__estoque += quantidade
            return "Produtos adicionados ao estoque!"
        return "Quantidade inválida."

    def remover_estoque(self, quantidade):
        if quantidade <= 0:
            return "Quantidade inválida."

        if quantidade <= self.__estoque:
            self.__estoque -= quantidade
            return "Produto removido do estoque!"

        return "Estoque insuficiente."


class MetodoPagamento(ABC):

    @abstractmethod
    def pagar(self, valor):
        pass


class CartaoCredito(MetodoPagamento):

    def pagar(self, valor):
        return f"Pagamento de R$ {valor:.2f} realizado no cartão de crédito!"


class Pix(MetodoPagamento):

    def pagar(self, valor):
        return f"Pagamento de R$ {valor:.2f} realizado via PIX!"

class Boleto(MetodoPagamento):

    def pagar(self, valor):
        return f"Boleto gerado no valor de R$ {valor:.2f}!"

class Compra:

    def __init__(self, produto, quantidade, metodo_pagamento):
        self.produto = produto
        self.quantidade = quantidade
        self.metodo_pagamento = metodo_pagamento

    def finalizar_compra(self):

        if self.quantidade <= 0:
            return "Quantidade inválida."

        if self.quantidade > self.produto.consultar_estoque():
            return "Estoque insuficiente para realizar a compra."

        valor_total = self.produto.consultar_preco() * self.quantidade

        self.produto.remover_estoque(self.quantidade)

        print(f"\nProduto: {self.produto.nome}")
        print(f"Quantidade: {self.quantidade}")
        print(f"Valor total: R$ {valor_total:.2f}")

        return self.metodo_pagamento.pagar(valor_total)



nome = input("Digite o nome do produto: ")
preco = float(input("Digite o preço do produto: R$ "))
estoque = int(input("Digite a quantidade em estoque: "))

produto = Produto(nome, preco, estoque)


print("\n--- Métodos de Pagamento ---")
print("1 - Cartão de Crédito")
print("2 - PIX")
print("3 - Boleto")

opcao = input("Escolha o método de pagamento: ")

if opcao == "1":
    pagamento = CartaoCredito()
elif opcao == "2":
    pagamento = Pix()
elif opcao == "3":
    pagamento = Boleto()
else:
    pagamento = None
    print("Método de pagamento inválido.")


if pagamento is not None:

    quantidade_compra = int(input("Digite a quantidade que deseja comprar: "))

    compra = Compra(produto, quantidade_compra, pagamento)

    print("\n--- Resultado da Compra ---")
    print(compra.finalizar_compra())

    print(f"Estoque restante: {produto.consultar_estoque()}")
