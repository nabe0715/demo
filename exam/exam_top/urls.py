from django.urls import path
from . import views

app_name = 'exam_top'

urlpatterns = [
    path('', views.exam_top, name='exam_top'),
]
