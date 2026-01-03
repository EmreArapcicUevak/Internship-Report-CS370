from django.urls import path
from . import views

urlpatterns = [
    path('switches/', views.switch_list),
    path('switches/create/', views.create_switch),
]