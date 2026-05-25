from django.urls import path
from . import views

app_name = 'exam04'

urlpatterns = [
    path('', views.game_list, name='game_list'),
    path('create/', views.game_create, name='game_create'),
    path('create/confirm/', views.game_create_confirm, name='game_create_confirm'),
    path('<int:game_id>/', views.game_detail, name='game_detail'),
    path('<int:game_id>/update/', views.game_update, name='game_update'),
    path('<int:game_id>/update/confirm/', views.game_update_confirm, name='game_update_confirm'),
    path('<int:game_id>/delete/', views.game_delete, name='game_delete'),
]
