from django.db import models
from django.contrib.auth.models import User


class SweetPackage(models.Model):
    """
    Stores sweet tasting and custom party box packages for The Sugar Jar.
    Matches the schema documented in README.md.
    """
    class Meta:
        # Fix default Django pluralisation in the admin panel
        # Reference: Django Docs - Model Meta options (verbose_name_plural)
        # https://djangoproject.com
        verbose_name_plural = 'Sweet Packages'

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    serves_guests = models.PositiveIntegerField(default=10)
    dietary_info = models.CharField(
        max_length=200,
        default='Vegetarian options available'
    )

    def __str__(self):
        return f"{self.name} (£{self.price})"


class Booking(models.Model):
    """
    Main CRUD model allowing registered users to book a sweet package
    for a chosen date and time slot with double-booking prevention.
    """
    TIME_SLOT_CHOICES = [
        ('10:00', '10:00 AM - Morning Tasting'),
        ('12:30', '12:30 PM - Afternoon Session'),
        ('15:00', '3:00 PM - High Tea & Sweets'),
        ('17:30', '5:30 PM - Evening Party Slot'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sugar_bookings'
    )
    package = models.ForeignKey(
        SweetPackage,
        on_delete=models.CASCADE,
        related_name='package_bookings'
    )
    booking_date = models.DateField()
    time_slot = models.CharField(
        max_length=10,
        choices=TIME_SLOT_CHOICES,
        default='12:30'
    )
    guests = models.PositiveIntegerField(default=4)
    special_notes = models.TextField(
        max_length=400,
        blank=True,
        help_text="Allergies, vegan, or halal sweet preferences"
    )
    created_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Order upcoming bookings by soonest date and slot first
        # Reference: W3Schools Django QuerySet Order By
        # https://w3schools.com
        ordering = ['booking_date', 'time_slot']
        # Prevent two bookings for the exact same date and time slot (US04)
        # Reference: Django Docs - UniqueConstraint
        # https://djangoproject.com
        constraints = [
            models.UniqueConstraint(
                fields=['booking_date', 'time_slot'],
                name='unique_booking_slot'
            )
        ]

    def __str__(self):
        return (
            f"{self.user.username} - {self.package.name} "
            f"({self.booking_date} at {self.get_time_slot_display()})"
        )
