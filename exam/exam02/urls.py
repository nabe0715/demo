from django.urls import path
from . import views

app_name = 'exam02'

urlpatterns = [
    path('calc/<int:a>/<int:b>/', views.calc, name='calc'),
]
