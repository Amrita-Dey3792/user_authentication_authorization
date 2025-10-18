from django.urls import path
from .views import signup, user_login, profile

urlpatterns = [
    path('register/', signup, name='register'),
    path('login/', user_login, name='login'),
    path('profile/', profile, name='profile')
]
