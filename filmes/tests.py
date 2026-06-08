from django.test import TestCase
from .models import Filme

class FilmeTest(TestCase):
    def test_criar_filme(self):
        filme = Filme.objects.create(titulo="O Iluminado")
        self.assertEqual(str(filme), "O Iluminado")