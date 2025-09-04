from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('petlist/', views.pet_list, name='pet_list'),
    path('pets/<int:pk>/', views.pet_detail, name='pet_detail'),
     path("add/", views.add_pet, name="add_pet"),
     path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]
