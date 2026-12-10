#6 – Classe Veículo
#Crie uma classe Veiculo que represente um veículo de maneira genérica.
#Requisitos:
#Crie um método ligar().
#Crie um método desligar().
#Crie um método abstrato mover().
#Utilize o módulo abc do Python para implementar a abstração.
#Depois, crie duas classes:
#Carro
#Moto
#Cada uma deverá implementar seu próprio método mover().

from abc import ABC, abstractmethod

# Classe abstrata
class Veiculo(ABC):

    def ligar(self):
        return "O veículo está ligado!"

    def desligar(self):
        return "O veículo está desligado!"

    @abstractmethod
    def mover(self):
        pass


# Classe Carro
class Carro(Veiculo):

    def mover(self):
        return "O carro está andando pelas ruas!"


# Classe Moto
class Moto(Veiculo):

    def mover(self):
        return "A moto está andando pela estrada!"


# Criando os objetos
carro1 = Carro()
moto1 = Moto()

# Testando o carro
print(carro1.ligar())
print(carro1.mover())
print(carro1.desligar())

print("-------------------")

# Testando a moto
print(moto1.ligar())
print(moto1.mover())
print(moto1.desligar())
