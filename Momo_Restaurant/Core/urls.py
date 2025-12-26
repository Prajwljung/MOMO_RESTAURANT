from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('service/',service,name='service'),
    path('menu/',menu,name='menu'),
    path('contact/',contact,name='contact'),
    path('privacy/',privacy,name='privacy'),
    path('support/',support,name='support'),
    path('terms/',terms,name='terms'),
    path('register/',register,name='register'),
    path('log_in/',log_in,name='log_in'),
    path('log_out/',log_out,name='log_out'),
    path('change/',change,name='change'),
    path('getintouch/',getintouch,name='getintouch'),
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name="login/password_reset.html"), name='password_reset'),
    path('password_reset_done/', auth_views.PasswordResetDoneView.as_view(template_name="login/password_done.html"), name='password_reset_done'),
    path('password_reset_confirm/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('password_reset_complete/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    
]
