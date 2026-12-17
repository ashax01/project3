from django.contrib import admin
from django.urls import path, include

# Wire custom 404 error view for non-existent pages
# Reference: Django Docs - Customizing error views (handler404)
# https://djangoproject.com
handler404 = 'bookings.views.custom_404'



urlpatterns = [
    path('admin/', admin.site.urls),
    # Built-in authentication URLs (login, logout, password management)
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('bookings.urls')),
]






