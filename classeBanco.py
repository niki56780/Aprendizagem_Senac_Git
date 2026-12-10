#2 – Conta Bancária
#Crie uma classe ContaBancaria com os seguintes atributos:
#Cliente
#Saldo
#Requisitos:
#O saldo deve ser pri#vado.
#Crie um método depo#sitar() para adicionar dinh#eiro.
#Crie um método saque() para retirar dinheiro#.
#Obs:Não permita saques superiores ao saldo dispon#ível.
#Crie um método consultar_saldo()#

class ContaBancaria:
    def __init__(self, cliente, saldo):
        self.cliente = cliente
        self.__saldo = saldo

    # Método para depositar dinheiro
    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print("Depósito realizado com sucesso!")
        else:
            print("O valor do depósito deve ser positivo.")

    # Método para sacar dinheiro
    def saque(self, valor):
        if valor > self.__saldo:
            print("Saldo insuficiente!")
        elif valor > 0:
            self.__saldo -= valor
            print("Saque realizado com sucesso!")
        else:
            print("O valor do saque deve ser positivo.")

    # Método para consultar o saldo
    def consultar_saldo(self):
        return self.__saldo


# Criando uma conta
conta1 = ContaBancaria("Maria", 1000)

# Consultando o saldo
print("Saldo atual:", conta1.consultar_saldo())

# Realizando um depósito
conta1.depositar(500)

# Realizando um saque
conta1.saque(200)

# Consultando o saldo novamente
print("Saldo final:", conta1.consultar_saldo())
