from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from app.models import Dados, Imagem

# Create your views here.

def entrar(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, 'Usuário ou senha inválidos')
    return render(request, 'entrar.html')

@login_required
def index(request):
    dados = Dados.objects.all()
    return render(request, 'index.html', {'dados': dados})

def adicionar(request):
    if request.method == 'POST':
        nome = request.POST['nome']
        idade = request.POST['idade']
        datanasc = request.POST['data_nascimento']
        cargo = request.POST['cargo']
        numero = request.POST['numero']
        telefone = request.POST['telefone']
        cpf = request.POST['cpf']
        rg = request.POST['rg']
        dataregistro = request.POST['data_registro']
        categoria = request.POST['categoria']
        posicao = request.POST['posicao']
        altura = request.POST['altura']
        peso = request.POST['peso']
        endereco = request.POST['endereco']
        cep = request.POST['cep']
        imagens = request.FILES.getlist('imagens')
        foto = request.FILES.get('foto')

        obj = Dados(
            nome=nome, 
            idade=idade,
            datanasc=datanasc,
            cargo=cargo,
            numero=numero,
            telefone=telefone,
            cpf=cpf,
            rg=rg,
            dataregistro=dataregistro,
            categoria=categoria,
            posicao=posicao,
            altura=altura,
            peso=peso,
            endereco=endereco,
            cep=cep,
            foto=foto
        )
        obj.save()
        
        if imagens:
            for img in imagens:
                img_obj = Imagem(dados=obj, imagem=img)
                print(img)
                img_obj.save()
        messages.success(request, 'Atleta cadastrado com sucesso!')
        return redirect('index')
    return render(request, 'adicionar.html')

def detalhes(request, id):
    membro = Dados.objects.get(id=id)
    imagens = Imagem.objects.filter(dados=membro)
    return render(request, 'detalhes.html', {'membro': membro, 'imagens': imagens})

def editar(request, id):
    membro = Dados.objects.get(id=id)
    if request.method == 'POST':
        membro.nome = request.POST['nome']
        membro.idade = request.POST['idade']
        membro.datanasc = request.POST['data_nascimento']
        membro.cargo = request.POST['cargo']
        membro.numero = request.POST['numero']
        membro.telefone = request.POST['telefone']
        membro.cpf = request.POST['cpf']
        membro.rg = request.POST['rg']
        membro.dataregistro = request.POST['data_registro']
        membro.categoria = request.POST['categoria']
        membro.posicao = request.POST['posicao']
        membro.altura = request.POST['altura']
        membro.peso = request.POST['peso']
        membro.endereco = request.POST['endereco']
        membro.cep = request.POST['cep']
        
        for img in request.FILES.getlist('imagens'):
            img_obj = Imagem(dados=membro, imagem=img)
            img_obj.save()
        membro.foto = request.FILES.get('foto')
        membro.save()
        messages.success(request, 'Atleta editado com sucesso!')
        return redirect('index')
    return render(request, 'editar.html', {'membro': membro})

def excluir(request, id):
    membro = Dados.objects.get(id=id)
    membro.delete()
    messages.success(request, 'Atleta excluído com sucesso!')
    return redirect('index')

def barra_pesquisa(request):
    query = request.GET.get('search', '')
    dados = Dados.objects.filter(nome__icontains=query)
    return render(request, 'index.html', {'dados': dados})