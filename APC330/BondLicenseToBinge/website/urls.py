from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('connery/', views.connery, name='connery'),
    path('lazenby/', views.lazenby, name='lazenby'),
    path('moore/', views.moore, name='moore'),
    path('dalton/', views.dalton, name='dalton'),
    path('brosnan/', views.brosnan, name='brosnan'),
    path('craig/', views.craig, name='craig'),
    path('survey/', views.survey, name='survey'),
]