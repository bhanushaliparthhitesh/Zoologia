from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('animal/<slug:slug>/', views.animal_detail, name='animal_detail'),
    path('search/', views.search, name='search'),
    path('browse/<str:letter>/', views.browse_by_letter, name='browse_by_letter'),
    path('collections/red/', views.red_animals, name='red_animals'),
]
