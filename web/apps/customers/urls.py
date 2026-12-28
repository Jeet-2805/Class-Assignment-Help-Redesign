from django.urls import path
from django.views.generic import TemplateView

app_name = "customers"
urlpatterns = [
    path("login/",TemplateView.as_view(template_name="customers/login.html"),name="login"),
    path("register/",TemplateView.as_view(template_name="customers/register.html"),name="register"),
]