from django.urls import path
from django.views.generic import TemplateView

app_name = "enquiries"
urlpatterns = [
    path("",TemplateView.as_view(template_name="enquiries/contact.html"),name="contact"),
]