from django.urls import path
from django.views.generic import TemplateView

from . import views

app_name = "content"
urlpatterns = [
    path("", views.home, name="home"),
    path("services/",TemplateView.as_view(template_name="content/service.html"),name="services"),
    path("pricing/",TemplateView.as_view(template_name="content/pricing.html"),name="pricing"),
]