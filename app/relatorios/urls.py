from django.urls import path

from .views import RelatorioDashboardView

app_name = 'relatorios'

urlpatterns = [
    path('', RelatorioDashboardView.as_view(), name='index'),
]
