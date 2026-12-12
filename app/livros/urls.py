from django.urls import path

from .views import LivroCreateView, LivroDeleteView, LivroListView, LivroUpdateView

app_name = 'livros'

urlpatterns = [
    path('', LivroListView.as_view(), name='lista'),
    path('novo/', LivroCreateView.as_view(), name='novo'),
    path('<int:pk>/editar/', LivroUpdateView.as_view(), name='editar'),
    path('<int:pk>/excluir/', LivroDeleteView.as_view(), name='excluir'),
]
