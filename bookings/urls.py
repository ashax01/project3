from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('book/', views.create_booking, name='create_booking'),
    path(
        'edit/<int:booking_id>/',
        views.edit_booking,
        name='edit_booking'
    ),
    path(
        'cancel/<int:booking_id>/',
        views.delete_booking,
        name='delete_booking'
    ),
]







