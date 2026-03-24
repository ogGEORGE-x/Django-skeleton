from django.urls import path
from gapp import views


urlpatterns={
    path('',views.home,name='home'),
    path('/about',views.aboutus,name='aboutus'),
    path('/contact',views.contactus,name='contactus'),
    path('/gallery',views.gallery,name='gallery'),
    path('/services',views.services,name='services')
}