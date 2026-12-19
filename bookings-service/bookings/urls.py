from django.urls import path

from .views import (BookCDView, BookRetrieve, BookDestroy)

urlpatterns= [
    path("bookings/", BookCDView.as_view(), name="bookings"),
    path("bookings/get/", BookRetrieve.as_view(), name="retrieve"),
    path("bookings/delete/<uuid:pk>/", BookDestroy.as_view(), name="destroy"),
]