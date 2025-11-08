from django.urls import path
from .views import HomeView, RegView, LoginView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('register/', RegView.as_view(), name='Reg'),
    path('login/', LoginView.as_view(), name='login'),
]
