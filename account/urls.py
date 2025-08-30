# account/urls.py
from django.urls import path
from account import views

app_name = 'account'


urlpatterns = [
    path('api/register/', views.RegisterView.as_view(), name='register'),
    path('api/login/', views.LoginView.as_view(), name='login'),
]