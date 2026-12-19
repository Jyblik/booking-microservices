from django.urls import path

from .views import (Register, Login, RetrieveUser)

urlpatterns = [
    path('register/', Register.as_view(), name="register"),
    path('login/', Login.as_view(), name="login"),
    path('retrieveuser/<uuid:pk>/', RetrieveUser.as_view(), name="retrieveuser"),
]