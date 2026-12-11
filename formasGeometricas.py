#9 – Sistema de Formas Geométricas
#Crie uma classe abstrata FormaGeometrica.
#Requisitos:
#Crie um método abstrato calcular_area().
#Crie uma classe Quadrado.
#Crie uma classe Retangulo.
#Crie uma classe Circulo.
#Cada classe deverá calcular sua própria área.
from abc import ABC, abstractmethod

class FormaGeometrica(ABC):
    @abstractmethod
    def calcular_area(self) -> float:
      pass
class Quadrado(FormaGeometrica):

    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado ** 2


class Retangulo(FormaGeometrica):

    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura


class Circulo(FormaGeometrica):

    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return 3.14 * (self.raio ** 2)

lado = float(input("Digite o lado do quadrado: "))
base = float(input("Digite a base do retângulo: "))
altura = float(input("Digite a altura do retângulo: "))
raio = float(input("Digite o raio do círculo: "))


q = Quadrado(lado)
r = Retangulo(base, altura)
c = Circulo(raio)


print(f"Área do quadrado: {q.calcular_area()}")
print(f"Área do retângulo: {r.calcular_area()}")
print(f"Área do círculo: {c.calcular_area():.2f}")