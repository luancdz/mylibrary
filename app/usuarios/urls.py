from django.urls import path

from .views import UsuarioCreateView, UsuarioDeleteView, UsuarioListView, UsuarioUpdateView

app_name = 'usuarios'

urlpatterns = [
    path('', UsuarioListView.as_view(), name='lista'),
    path('novo/', UsuarioCreateView.as_view(), name='novo'),
    path('<int:pk>/editar/', UsuarioUpdateView.as_view(), name='editar'),
    path('<int:pk>/excluir/', UsuarioDeleteView.as_view(), name='excluir'),
]
