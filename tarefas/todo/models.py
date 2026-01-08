from django.db import models


class Task(models.Model):
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    data = models.DateTimeField(default=None, null=True)
    descricao = models.CharField(default=None, null=True)
    

    def __str__(self):
        return self.title
