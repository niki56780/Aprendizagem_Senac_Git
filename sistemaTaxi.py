#12 – Sistema de Transporte
#Desenvolva um sistema para gerenciar diferentes tipos de transporte.
#Requisitos:
#Crie uma classe abstrata Transporte.
#Crie um método abstrato calcular_tarifa().
#Crie um método abstrato iniciar_viagem().
#Utilize encapsulamento para proteger a quantidade de passageiros.
#Crie as classes Onibus, Metro e Taxi.
#Cada transporte deverá calcular sua tarifa de maneira diferente.


from abc import ABC, abstractmethod

# Classe abstrata Transporte
class Transporte(ABC):

    def __init__(self, quantidade_passageiros):
        self.__quantidade_passageiros = quantidade_passageiros

    # Método para consultar passageiros
    def consultar_passageiros(self):
        return self.__quantidade_passageiros

    @abstractmethod
    def calcular_tarifa(self):
        pass

    @abstractmethod
    def iniciar_viagem(self):
        pass


# Classe Onibus
class Onibus(Transporte):

    def calcular_tarifa(self):
        return 5.00 * self.consultar_passageiros()

    def iniciar_viagem(self):
        return "Viagem de ônibus iniciada!"


# Classe Metro
class Metro(Transporte):

    def calcular_tarifa(self):
        return 4.50 * self.consultar_passageiros()

    def iniciar_viagem(self):
        return "Viagem de metrô iniciada!"


# Classe Taxi
class Taxi(Transporte):

    def calcular_tarifa(self):
        return 8.00 + (2.50 * self.consultar_passageiros())

    def iniciar_viagem(self):
        return "Corrida de táxi iniciada!"


# Entrada de dados
passageiros_onibus = int(input("Quantidade de passageiros do ônibus: "))
passageiros_metro = int(input("Quantidade de passageiros do metrô: "))
passageiros_taxi = int(input("Quantidade de passageiros do táxi: "))


# Criação dos objetos
onibus = Onibus(passageiros_onibus)
metro = Metro(passageiros_metro)
taxi = Taxi(passageiros_taxi)


# Exibição dos resultados
print("\n--- Sistema de Transporte ---")

print("\nÔnibus:")
print(onibus.iniciar_viagem())
print(f"Passageiros: {onibus.consultar_passageiros()}")
print(f"Tarifa total: R$ {onibus.calcular_tarifa():.2f}")

print("\nMetrô:")
print(metro.iniciar_viagem())
print(f"Passageiros: {metro.consultar_passageiros()}")
print(f"Tarifa total: R$ {metro.calcular_tarifa():.2f}")

print("\nTáxi:")
print(taxi.iniciar_viagem())
print(f"Passageiros: {taxi.consultar_passageiros()}")
print(f"Tarifa total: R$ {taxi.calcular_tarifa():.2f}")
