from django.urls import path
from . import views
from django.contrib.auth import authenticate
from .views import SignupView, LogoutView, LoginView


app_name = "oox"
urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("signup/", SignupView.as_view(), name="signup"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
