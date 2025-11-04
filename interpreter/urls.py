from django.urls import path
from . import views

urlpatterns = [
    # O caminho raiz do app agora usa a view interpretar_pdf
    path('', views.interpretar_pdf, name='interpretar_pdf'), #
]
