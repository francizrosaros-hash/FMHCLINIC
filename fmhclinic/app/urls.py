from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing_page'),
    path('services/', views.services_page, name='services_page'),
    path('about/', views.aboutus_page, name='aboutus_page'),
    path('contact/', views.contact_page, name='contact_page'),
    path('login/', views.login_page, name='login_page'),
    path('register/', views.register_page, name='register_page'),
]
