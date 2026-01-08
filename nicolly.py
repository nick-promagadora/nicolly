class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        return f"olá,meu nome é {self.nome} e tenho {self.idade} anos."
    
    def envelhecer(self, anos):
        self.idade += anos
        return f"{self.nome} agora tem {self.idade} anos."
    
# Uso   
pessoa1 = Pessoa("Esther", 14)
print(pessoa1.apresentar()) # Olá, meu nome é Esther e tenho 14 anos.
print(pessoa1.envelhecer(4)) # Esther agora tem 18 anos.