class Ano:
    def __init__(self, ano):
        self.ano = ano
    def verificar_bissexto(self):
        if (self.ano % 4 == 0 and self.ano % 100 != 0) or (self.ano % 400 == 0):
            return True
        else:
            return False
verificar = int(input("Digite um ano para verificar se é bissexto: "))
ano = Ano(verificar)
if ano.verificar_bissexto():
    print(f"O ano {ano.ano} é bissexto.")
else:
    print(f"O ano {ano.ano} não é bissexto.")