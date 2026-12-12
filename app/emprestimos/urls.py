from django.urls import path

from .views import EmprestimoDevolucaoView, EmprestimoListView

app_name = 'emprestimos'

urlpatterns = [
    path('', EmprestimoListView.as_view(), name='lista'),
    path('devolver/', EmprestimoDevolucaoView.as_view(), name='devolver'),
]
