#5 – Sistema de Senhas
#Crie uma classe Usuario com:
#nome_usuario
#senha
#Requisitos:
#A senha deve ser um atributo privado.
#Crie um método para alterar a senha.
# A nova senha deve possuir pelo menos 8 caracteres.
#Crie um método para verificar se uma senha informada está correta.
#Nunca exiba a senha diretamente. Obs: ele deve retornar um: “login ou senha
#errada, tente novamente.”

class Usuario:
    def __init__(self, nome_usuario, senha):
        self.nome_usuario = nome_usuario

        if len(senha) >= 8:
            self.__senha = senha
        else:
            self.__senha = None
            print("A senha deve possuir pelo menos 8 caracteres.")

    # Método para alterar a senha
    def alterar_senha(self, nova_senha):
        if len(nova_senha) >= 8:
            self.__senha = nova_senha
            print("Senha alterada com sucesso!")
        else:
            print("A senha deve possuir pelo menos 8 caracteres.")

    # Método para verificar a senha
    def verificar_senha(self, senha_informada):
        if self.__senha is not None and senha_informada == self.__senha:
            print("Login realizado com sucesso!")
            return True
        else:
            print("Login ou senha errada, tente novamente.")
            return False


# Criando um usuário
usuario1 = Usuario("Maria", "12345678")

# Verificando a senha
usuario1.verificar_senha("12345678")

# Tentando verificar uma senha errada
usuario1.verificar_senha("98765432")

# Alterando a senha
usuario1.alterar_senha("abcdefgh")

# Verificando a nova senha
usuario1.verificar_senha("abcdefgh")
