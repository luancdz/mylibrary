from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('livros/', include('livros.urls')),
    path('usuarios/', include('usuarios.urls')),
    path('emprestimos/', include('emprestimos.urls')),
    path('relatorios/', include('relatorios.urls')),
    path('admin/', admin.site.urls),
]
