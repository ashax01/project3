from django.db import models

# from django.db import models
from django.contrib.auth.models import User


class Package(models.Model):
    """
    Stores sweet cart / dessert table package options for The Sugar Jar
    (e.g., Kids Party Jar, Wedding Sweet Table, Corporate Treat Box).
    """
    class Meta:
        # Fix default Django pluralisation in the admin panel
        # Reference: Django Docs - Model Meta options (verbose_name_plural)
        # https://djangoproject.com
        verbose_name_plural = 'Packages'

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    guest_capacity = models.PositiveIntegerField(default=30)

    def __str__(self):
        return f"{self.name} (£{self.price})"


class Booking(models.Model):
    """
    Main CRUD model allowing registered users to book a sweet package
    for a specific event date and manage their reservation.
    """
    STATUS_CHOICES = [
        ('pending', 'Pending Confirmation'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sugar_bookings'
    )
    package = models.ForeignKey(
        Package,
        on_delete=models.CASCADE,
        related_name='package_bookings'
    )
    event_date = models.DateField()
    event_time = models.TimeField()
    guest_count = models.PositiveIntegerField(default=20)
    dietary_notes = models.TextField(
        max_length=400,
        blank=True,
        help_text="Allergies, vegan, or halal sweet preferences"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    class Meta:
        # Order upcoming bookings by soonest event date first
        # Reference: W3Schools Django QuerySet Order By
        # https://w3schools.com
        ordering = ['event_date', 'event_time']

    def __str__(self):
        return f"{self.user.username} - {self.package.name} ({self.event_date})"
Create your models here.
