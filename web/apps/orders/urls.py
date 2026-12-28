from django.urls import path
from django.views.generic import TemplateView

app_name = "orders"
urlpatterns = [
    path("new/",TemplateView.as_view(template_name="orders/new.html"),name="new"),
]