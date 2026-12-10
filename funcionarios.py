#4 – Cadastro de Funcionários
#Crie uma classe Funcionario com:
#nome
#Salario
#Requisitos:
#O salário deve ser protegido por encapsulamento.
#Crie um método para consultar o salário.
#Crie um método para aumentar o salário em determinada porcentagem.
#Não permita salários negativos.
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome

        if salario >= 0:
            self.__salario = salario
        else:
            self.__salario = 0
            print("O salário não pode ser negativo.")

    # Método para consultar o salário
    def consultar_salario(self):
        return self.__salario

    # Método para aumentar o salário
    def aumentar_salario(self, porcentagem):
        if porcentagem > 0:
            aumento = self.__salario * (porcentagem / 100)
            self.__salario += aumento
            print("Salário aumentado com sucesso!")
        else:
            print("A porcentagem deve ser positiva.")


# Criando um funcionário
funcionario1 = Funcionario("Maria", 2000)

# Consultando o salário atual
print("Salário atual:", funcionario1.consultar_salario())

# Aumentando o salário em 10%
funcionario1.aumentar_salario(10)

# Consultando o novo salário
print("Novo salário:", funcionario1.consultar_salario())
