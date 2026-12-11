#11 – Sistema de Biblioteca
#Desenvolva um sistema de biblioteca utilizando POO.
#Crie uma classe Livro com:
#Título.
#Autor.
#Quantidade disponível.
#Requisitos:
#Utilize encapsulamento para proteger a quantidade disponível.
#Crie métodos para emprestar e devolver livros.
#Não permita emprestar livros indisponíveis.
#Crie também uma classe abstrata UsuarioBiblioteca, com um método abstrato
#consultar_limite_emprestimos().
#Implemente duas classes:
#Aluno
#Professor
#Cada uma deverá possuir um limite diferente de empréstimos.


from abc import ABC, abstractmethod

# Classe Livro
class Livro:

    def __init__(self, titulo, autor, quantidade_disponivel):
        self.titulo = titulo
        self.autor = autor
        self.__quantidade_disponivel = quantidade_disponivel

    # Método para consultar quantidade disponível
    def consultar_quantidade(self):
        return self.__quantidade_disponivel

    # Método para emprestar livro
    def emprestar(self):
        if self.__quantidade_disponivel > 0:
            self.__quantidade_disponivel -= 1
            return "Livro emprestado com sucesso!"
        else:
            return "Livro indisponível para empréstimo."

    # Método para devolver livro
    def devolver(self):
        self.__quantidade_disponivel += 1
        return "Livro devolvido com sucesso!"


# Classe abstrata UsuarioBiblioteca
class UsuarioBiblioteca(ABC):

    def __init__(self, nome):
        self.nome = nome

    @abstractmethod
    def consultar_limite_emprestimos(self):
        pass


# Classe Aluno
class Aluno(UsuarioBiblioteca):

    def consultar_limite_emprestimos(self):
        return 3


# Classe Professor
class Professor(UsuarioBiblioteca):

    def consultar_limite_emprestimos(self):
        return 5


# Entrada de dados do livro
titulo = input("Digite o título do livro: ")
autor = input("Digite o autor do livro: ")
quantidade = int(input("Digite a quantidade disponível: "))

# Criação do objeto Livro
livro = Livro(titulo, autor, quantidade)


# Criação dos usuários
nome_aluno = input("\nDigite o nome do aluno: ")
nome_professor = input("Digite o nome do professor: ")

aluno = Aluno(nome_aluno)
professor = Professor(nome_professor)


# Exibição das informações
print("\n--- Informações do Livro ---")
print(f"Título: {livro.titulo}")
print(f"Autor: {livro.autor}")
print(f"Quantidade disponível: {livro.consultar_quantidade()}")


print("\n--- Limite de Empréstimos ---")
print(f"Aluno: {aluno.nome}")
print(f"Limite: {aluno.consultar_limite_emprestimos()} livros")

print(f"\nProfessor: {professor.nome}")
print(f"Limite: {professor.consultar_limite_emprestimos()} livros")


# Testando empréstimo e devolução
print("\n--- Teste de Empréstimo ---")
print(livro.emprestar())
print(f"Quantidade disponível: {livro.consultar_quantidade()}")

print("\n--- Teste de Devolução ---")
print(livro.devolver())
print(f"Quantidade disponível: {livro.consultar_quantidade()}")
