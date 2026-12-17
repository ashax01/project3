from datetime import date
from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):
    """
    Form for creating and editing a SweetPackage booking.
    Includes defensive validation against past dates and double bookings.
    """
    class Meta:
        model = Booking
        fields = [
            'package',
            'booking_date',
            'time_slot',
            'guests',
            'special_notes',
        ]
        # Use HTML5 date picker and Bootstrap form classes
        # Reference: Django Docs - Customizing widget instances
        # https://djangoproject.com
        widgets = {
            'package': forms.Select(attrs={'class': 'form-select'}),
            'booking_date': forms.DateInput(
                attrs={'type': 'date', 'class': 'form-control'}
            ),
            'time_slot': forms.Select(attrs={'class': 'form-select'}),
            'guests': forms.NumberInput(
                attrs={'class': 'form-control', 'min': 1, 'max': 100}
            ),
            'special_notes': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Any allergies, vegan, or halal requests?',
                }
            ),
        }

    def clean_booking_date(self):
        """Prevent customers from booking dates in the past."""
        chosen_date = self.cleaned_data.get('booking_date')
        if chosen_date and chosen_date < date.today():
            raise forms.ValidationError(
                "Please choose today or a future date for your booking."
            )
        return chosen_date

    def clean(self):
        """
        Enforce US04 Double-Booking Protection before saving.
        Excludes the current booking instance when editing an existing slot.
        Reference: Stack Overflow - Exclude current instance in form clean()
        https://stackoverflow.com
        """
        cleaned_data = super().clean()
        chosen_date = cleaned_data.get('booking_date')
        chosen_slot = cleaned_data.get('time_slot')

        if chosen_date and chosen_slot:
            clash = Booking.objects.filter(
                booking_date=chosen_date,
                time_slot=chosen_slot,
            )
            if self.instance and self.instance.pk:
                clash = clash.exclude(pk=self.instance.pk)
            if clash.exists():
                raise forms.ValidationError(
                    "Sorry, that date and time slot is already booked. "
                    "Please pick another time or date."
                )
        return cleaned_data
