from django.urls import path
from . import views
app_name = 'portfolio'

urlpatterns = [
    path('', views.home, name='home'),
    path('eduction/', views.education, name='education'),
    path('skills/', views.skills, name='skills'),
    path('contact/', views.contact, name='contact'),
]