from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_filmes),
    path('lancamentos/', views.listar_lancamentos),

    path('<int:id>/', views.buscar_filme_por_id),

    path('classificacao/<str:classificacao>/', views.buscar_por_classificacao),

    path('busca/<str:palavra>/', views.buscar_filmes),
]