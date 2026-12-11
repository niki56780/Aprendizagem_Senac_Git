#8 – Sistema de Funcionários
#Crie uma classe abstrata Funcionario.
#Requisitos:
#A classe deverá possuir os atributos nome e matricula.
#Crie um método abstrato chamado calcular_salario().
#Crie uma classe FuncionarioCLT.
#Crie uma classe FuncionarioPJ.
#Cada classe deverá implementar seu próprio cálculo de salário.

class Funcionario:
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    def calcular_salario(self):
        raise NotImplementedError("Subclasses must implement this method")

class FuncionarioCLT(Funcionario):
    def __init__(self, nome, matricula, salario_base):
        super().__init__(nome, matricula)
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base

class FuncionarioPJ(Funcionario):
    def __init__(self, nome, matricula, valor_hora, horas_trabalhadas):
        super().__init__(nome, matricula)
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas

    def calcular_salario(self):
        return self.valor_hora * self.horas_trabalhadas


nome_clt = input("Digite o nome do funcionário CLT: ")
matricula_clt = input("Digite a matrícula: ")
salario_base = float(input("Digite o salário base: "))
valor_hora = float(input("Digite o valor da hora: "))
horas_trabalhadas = float(input("Digite as horas trabalhadas: "))

nome_pj = input("Digite o nome do funcionário PJ: ")
matricula_pj = input("Digite a matrícula: ")
valor_hora = float(input("Digite o valor da hora: "))
horas_trabalhadas = float(input("Digite as horas trabalhadas: "))


clt = FuncionarioCLT(nome_clt, matricula_clt, salario_base)

pj = FuncionarioPJ(nome_pj, matricula_pj, valor_hora, horas_trabalhadas)



       
print("\n--- Dados dos Funcionários CLT---")

print(f"Nome: {clt.nome}")
print(f"Matrícula: {clt.matricula}")
print(f"Salário CLT: R$ {clt.calcular_salario():.2f}")

print("-------------- Dados do Funcionario PJ ----------------")

print(f"Nome: {pj.nome}")
print(f"Matrícula: {pj.matricula}")
print(f"Salário PJ: R$ {pj.calcular_salario():.2f}")