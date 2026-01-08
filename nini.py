class Aluno:
    def __init__(self, nome, idade):
      self.nome = nome
      self.idade = idade 
      self.notas = []

    def adicionar_nota(self, nota):
       self.notas.append(nota)
    def calcular_media(self):
       soma = sum(self.notas)
       quantidade = len(self.notas)
       return soma/quantidade
    def apresentar(self):
        return f"{self.nome}, {self.idade} anos, média: {self.calcular_media()}"
    
aluno = Aluno("Carlo", 20)
aluno.adicionar_nota(8.5)
aluno.adicionar_nota(9.0)
aluno.adicionar_nota(7.5)

print(aluno.apresentar())



