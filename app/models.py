from django.db import models


# Create your models here.

class Dados(models.Model):
    nome = models.CharField(max_length=255)
    idade = models.CharField(max_length=255)
    datanasc = models.CharField(max_length=255)
    cargo = models.CharField(max_length=255)
    numero = models.CharField(max_length=255)
    telefone = models.CharField(max_length=255)
    cpf = models.CharField(max_length=255)
    rg = models.CharField(max_length=255)
    dataregistro = models.CharField(max_length=255)
    categoria = models.CharField(max_length=255)
    posicao = models.CharField(max_length=255)
    altura = models.CharField(max_length=255)
    peso = models.CharField(max_length=255)
    endereco = models.CharField(max_length=255)
    cep = models.CharField(max_length=255)
    foto = models.ImageField(upload_to='imagens/', null=True, blank=True)

    def __str__(self):
        return self.nome

class Imagem(models.Model):
    dados = models.ForeignKey(Dados, related_name='imagens', on_delete=models.CASCADE)
    imagem = models.ImageField(upload_to='imagens/')

    def __str__(self):
        return f"Imagem de {self.dados.nome}"
