from django.urls import path

from . import views

urlpatterns = [
    path('facebook', views.profile_view, name='facebook-profile'),
]