from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from .models import SweetPackage, Booking
from .forms import BookingForm


def home(request):
    """Display homepage with all available SweetPackage options (US01)."""
    packages = SweetPackage.objects.all()
    return render(request, 'bookings/home.html', {'packages': packages})


def register(request):
    """Allow new customers to register an account (US02)."""
    if request.user.is_authenticated:
        return redirect('my_bookings')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f"Welcome to The Sugar Jar, {user.username}!"
            )
            return redirect('my_bookings')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})




@login_required
def my_bookings(request):
    """Read operation: list all bookings belonging to the logged-in user."""
    user_bookings = Booking.objects.filter(user=request.user)
    return render(
        request,
        'bookings/my_bookings.html',
        {'bookings': user_bookings}
    )


@login_required
def create_booking(request):
    """Create operation: allow logged-in users to book a sweet package."""
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            messages.success(
                request,
                "Your sweet package booking confirmed!"
            )
            return redirect('my_bookings')
    else:
        form = BookingForm()

    return render(
        request,
        'bookings/booking_form.html',
        {'form': form, 'editing': False}
    )


@login_required
def edit_booking(request, booking_id):
    """
    Update operation: allow booking owner to modify their reservation.
    Blocks other users from editing bookings they do not own.
    """
    booking = get_object_or_404(Booking, pk=booking_id)

    if booking.user != request.user:
        messages.error(
            request,
            "You do not have permission to edit that booking."
        )
        return redirect('my_bookings')

    if request.method == 'POST':
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, "Your booking has been updated!")
            return redirect('my_bookings')
    else:
        form = BookingForm(instance=booking)

    return render(
        request,
        'bookings/booking_form.html',
        {'form': form, 'editing': True, 'booking': booking}
    )



@login_required
def delete_booking(request, booking_id):
    """
    Delete operation: confirm and cancel a reservation owned by the user.
    Reference: Django Docs - Deleting objects via POST confirmation
    https://djangoproject.com
    """
    booking = get_object_or_404(Booking, pk=booking_id)

    if booking.user != request.user:
        messages.error(
            request,
            "You do not have permission to cancel that booking."
        )
        return redirect('my_bookings')

    if request.method == 'POST':
        booking.delete()
        messages.success(request, "Your booking has been cancelled.")
        return redirect('my_bookings')

    return render(
        request,
        'bookings/confirm_delete.html',
        {'booking': booking}
    )




def custom_404(request, exception):
    """Render custom 404 error page for broken or non-existent URLs."""
    return render(request, '404.html', status=404)
