"""
URL configuration for setup project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app.views import index, entrar, adicionar, detalhes, editar, excluir, barra_pesquisa
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', entrar, name='entrar'),
    path('index/', index, name='index'),
    path('adicionar/', adicionar, name='adicionar'),
    path('detalhes/<int:id>/', detalhes, name='detalhes'),
    path('editar/<int:id>/', editar, name='editar'),
    path('excluir/<int:id>/', excluir, name='excluir'),
    path('search/', barra_pesquisa, name='barra_pesquisa'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


