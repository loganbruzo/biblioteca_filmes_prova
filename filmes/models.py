from django.db import models

class Filme(models.Model):

    CLASSIFICACAO_CHOICES = [
        ('LANCAMENTO', 'Lançamento'),
        ('CATALOGO', 'Catálogo'),
    ]

    titulo = models.CharField(max_length=200)
    diretor = models.CharField(max_length=100)
    ano = models.IntegerField()

    classificacao = models.CharField(
        max_length=20,
        choices=CLASSIFICACAO_CHOICES,
        default='CATALOGO'
    )

    def __str__(self):
        return self.titulo