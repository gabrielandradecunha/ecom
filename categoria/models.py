from django.db import models

# Create your models here.

class Categoria(models.Model):
    nome = models.CharField(max_length=50, unique=True)
    descricao = models.TextField(max_length=205, blank=True)
    imagem = models.ImageField(upload_to = 'fotos/categorias', blank=True)
    slug = models.SlugField(max_length=90, unique=True, null=True)
    
    def __str__(self):
        return self.nome