from django.test import TestCase

# Create your tests here.

"""
Automated unit tests for The Sugar Jar models, views, and CRUD security.
Credit: TestCase patterns referenced from Django Testing documentation
(https://djangoproject.com).
"""


from datetime import date, timedelta
from decimal import Decimal
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse
from .models import Booking, SweetPackage


class SweetPackageAndBookingTests(TestCase):
    """Automated unit tests for The Sugar Jar models, views, and CRUD security."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="sweetlover",
            email="sweet@example.com",
            password="StrongTestPassword123!"
        )
        self.other_user = User.objects.create_user(
            username="otherguest",
            email="other@example.com",
            password="StrongTestPassword123!"
        )
        self.package = SweetPackage.objects.create(
            name="Deluxe Artisan Tasting Box",
            description="Selection of 18 handmade bonbons and caramels.",
            price=Decimal("32.00"),
            serves_guests=4,
            dietary_info="Vegetarian, Nut-Free Options"
        )
        self.future_date = date.today() + timedelta(days=5)

    def test_sweet_package_string_representation(self):
        """Verify SweetPackage __str__ returns name and formatted price."""
        self.assertEqual(str(self.package), "Deluxe Artisan Tasting Box (£32.00)")

    def test_home_page_renders_packages(self):
        """Verify home page loads with HTTP 200 and displays active packages."""
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Deluxe Artisan Tasting Box")

    def test_my_bookings_requires_login(self):
        """Verify unauthenticated visitors are redirected away from My Bookings."""
        response = self.client.get(reverse("my_bookings"))
        self.assertEqual(response.status_code, 302)

    def test_authenticated_user_can_create_booking(self):
        """Verify logged-in user can submit a valid booking."""
        self.client.login(username="sweetlover", password="StrongTestPassword123!")
        response = self.client.post(reverse("create_booking"), {
            "package": self.package.id,
            "booking_date": self.future_date.isoformat(),
            "time_slot": "11:00",
            "guests": 2,
            "special_notes": "Birthday celebration"
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Booking.objects.count(), 1)
        booking = Booking.objects.first()
        self.assertEqual(booking.user, self.user)

    def test_double_booking_same_date_and_slot_prevented(self):
        """Verify database blocks two bookings on the same date and time slot."""
        Booking.objects.create(
            user=self.user,
            package=self.package,
            booking_date=self.future_date,
            time_slot="14:00",
            guests=2
        )
        with self.assertRaises(IntegrityError):
            Booking.objects.create(
                user=self.other_user,
                package=self.package,
                booking_date=self.future_date,
                time_slot="14:00",
                guests=3
            )

    def test_user_cannot_edit_another_users_booking(self):
        """Verify users receive 404 when trying to edit another user's booking."""
        booking = Booking.objects.create(
            user=self.user,
            package=self.package,
            booking_date=self.future_date,
            time_slot="16:00",
            guests=2
        )
        self.client.login(username="otherguest", password="StrongTestPassword123!")
        response = self.client.get(reverse("edit_booking", args=[booking.id]))
        self.assertEqual(response.status_code, 404)

