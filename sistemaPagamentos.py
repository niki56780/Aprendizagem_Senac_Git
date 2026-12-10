#7 – Sistema de Pagamentos
#Crie uma classe abstrata Pagamento.
#Requisitos:
#Crie um método abstrato chamado processar_pagamento().
#Crie uma classe PagamentoCartao.
#Crie uma classe PagamentoPix.
#Cada classe deverá implementar o método de processamento de pagamento
#de maneira diferente.obs: podem retornar uma mensagem diferente no return.

from abc import ABC, abstractmethod

# Classe abstrata
class Pagamento(ABC):

    @abstractmethod
    def processar_pagamento(self):
        pass


# Classe PagamentoCartao
class PagamentoCartao(Pagamento):

    def processar_pagamento(self):
        return "Pagamento realizado com cartão!"


# Classe PagamentoPix
class PagamentoPix(Pagamento):

    def processar_pagamento(self):
        return "Pagamento realizado via PIX!"


# Criando os objetos
cartao = PagamentoCartao()
pix = PagamentoPix()

# Processando os pagamentos
print(cartao.processar_pagamento())
print(pix.processar_pagamento())
