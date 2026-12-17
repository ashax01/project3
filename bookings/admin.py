from django.contrib import admin

# from django.contrib import admin
from .models import SweetPackage, Booking


@admin.register(SweetPackage)
class SweetPackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'serves_guests', 'dietary_info')
    search_fields = ('name', 'description')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'package',
        'booking_date',
        'time_slot',
        'guests',
        'created_on',
    )
    list_filter = ('booking_date', 'time_slot', 'package')
    search_fields = ('user__username', 'special_notes')

