##Crie uma classe Pessoa com os seguintes atributos:
#nome
#idade
#Requisitos:
#Utilize encapsulamento para proteger o atributo idade.
#Crie um método para consultar a idade.
#Crie um método para alterar a idade.
#Não permita que a idade seja menor que zero.




class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.__idade = idade
        if self.__idade > 0:        
            print("perfeito idade apropriada.")
        else:
            print("A idade não pode ser menor que zero")
            return self.__idade  


    def consultar_idade(self):
        return self.__idade
    

    def mudar_idade(self, nova_idade):
        if nova_idade >= 0:
            self.__idade = nova_idade
            print("Idade alterada com sucesso!")
        else:
            print("A idade não pode ser menor que zero.")
            
pessoa1 = Pessoa("Maria", 20)

# Consultando a idade
print("Idade atual:", pessoa1.consultar_idade())

# Alterando a idade
pessoa1.mudar_idade(25)

# Consultando novamente
print("Nova idade:", pessoa1.consultar_idade())