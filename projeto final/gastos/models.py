from django.db import models

class Gastos (models.Model):
    TIPO_DESPESAS = 'despesas' 
    TIPO_RECEITAS = 'receitas'
    TIPO_CHOICES = [
        (TIPO_DESPESAS, 'Despesas'),
        (TIPO_RECEITAS, 'Receitas'),
    ]

    nome = models.CharField(max_length=100)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)    
    usuario = models.ForeignKey('auth.User', on_delete=models.CASCADE, null=False)  

    def __str__(self):
        return f"{self.nome} ({self.get_tipo_display()})"
    
class Meta:
    ordening = ['nome']
    
class Movimentacao(models.Model) :
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    descricao = models.CharField(max_length=225)
    data = models.DateField()
    categoria = models.ForeignKey('auth.User', on_delete=models.CASCADE, null=False)
    Usuario = models.ForeignKey('auth.User', on_delete=models.CASCADE, null=False)
