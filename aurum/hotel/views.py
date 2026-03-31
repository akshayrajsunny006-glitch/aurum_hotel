"""
hotel/views.py  —  All views for the Aurum Hotel system.
"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Sum, Q
from datetime import date, timedelta

from .models import Room, Booking, UserProfile, ContactMessage
from .forms  import LoginForm, RegisterForm, BookingForm, ContactForm, RoomForm, ProfileForm


# ── HELPERS ────────────────────────────────────────────────────────────────────

def is_staff(user):
    return user.is_authenticated and user.is_staff

staff_required = user_passes_test(is_staff, login_url='/login/')


# ── ERROR HANDLERS ─────────────────────────────────────────────────────────────

def error_404(request, exception=None):
    return render(request, '404.html', status=404)

def error_500(request):
    return render(request, '500.html', status=500)


# ── PUBLIC VIEWS ───────────────────────────────────────────────────────────────

def home(request):
    featured_rooms = Room.objects.filter(is_available=True).order_by('?')[:3]
    return render(request, 'home.html', {
        'featured_rooms': featured_rooms,
        'placeholder_rooms': [
            ('Deluxe King Room',   '12,500'),
            ('Premier City Suite', '22,000'),
            ('Royal Penthouse',    '45,000'),
        ],
        'default_amenities': [
            'Infinity Pool', 'Spa & Wellness', 'Fine Dining', '24/7 Concierge',
            'Private Butler', 'Airport Transfer', 'Curated Minibar', 'Pillow Menu',
        ],
    })


def rooms(request):
    qs = Room.objects.all().order_by('price')

    room_type = request.GET.get('type', '').strip()
    if room_type:
        qs = qs.filter(room_type__iexact=room_type)

    return render(request, 'rooms.html', {
        'rooms':    qs,
        'checkin':  request.GET.get('checkin', ''),
        'checkout': request.GET.get('checkout', ''),
    })


def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    return render(request, 'room_detail.html', {'room': room})


def about(request):
    return render(request, 'about.html', {
        'default_principles': [
            {'title': 'Sincere Attentiveness',
             'body':  'We observe, remember, and respond before you need to ask. Service is anticipation, not reaction.'},
            {'title': 'Craft in Every Detail',
             'body':  'From hand-stitched cushions to the temperature of your morning coffee, nothing is left to chance.'},
            {'title': 'Quiet Confidence',
             'body':  'Luxury does not announce itself. It is felt in the quality of silence, the weight of a door, the softness of linen.'},
        ],
        'default_team': [
            {'name': 'AKSHAY RAJ',     'role': 'General Manager',     'initials': 'AR'},
            {'name': 'CAHRAN TEJA',     'role': 'Head of Hospitality', 'initials': 'CT'},
            {'name': 'CAHARAN KUMAR', 'role': 'Executive Chef',      'initials': 'CK'},
            {'name': 'SAI VINAY',     'role': 'Spa Director',        'initials': 'SV'},
        ],
        'stats_band': [
            ('48',  'Rooms & Suites'),
            ('15+', 'Years of Excellence'),
            ('120', 'Dedicated Staff'),
            ('4.9', 'Average Rating'),
        ],
    })


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you. A member of our team will be in touch within 2 hours.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})


# ── AUTH ───────────────────────────────────────────────────────────────────────

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password'],
        )
        if user:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}.')
            return redirect(request.POST.get('next') or 'dashboard')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html', {
        'form': form,
        'next': request.GET.get('next', ''),
    })


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been signed out.')
    return redirect('home')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f'Welcome to Aurum, {user.first_name or user.username}.')
        return redirect('dashboard')

    return render(request, 'register.html', {'form': form})


# ── BOOKING FLOW ───────────────────────────────────────────────────────────────

@login_required
def book_room(request, room_id):
    room = get_object_or_404(Room, pk=room_id, is_available=True)
    form = BookingForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        booking        = form.save(commit=False)
        booking.user   = request.user
        booking.room   = room
        booking.nights = (booking.checkout - booking.checkin).days
        base           = float(room.price) * booking.nights
        addons         = 0
        if booking.breakfast:        addons += 850 * booking.nights
        if booking.airport_transfer: addons += 2000
        if booking.spa_package:      addons += 3500
        booking.total_price = base + addons
        booking.status      = 'pending'
        booking.save()
        return redirect('booking_confirm', pk=booking.pk)

    return render(request, 'booking_form.html', {
        'room': room,
        'form': form,
        'room_capacity_range': range(1, (room.capacity or 4) + 1),
    })


@login_required
def booking_confirm(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'booking_confirm.html', {'booking': booking})


# ── GUEST DASHBOARD ────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    qs      = Booking.objects.filter(user=request.user)
    today   = date.today()
    stats   = {
        'total_bookings': qs.count(),
        'upcoming':       qs.filter(checkin__gte=today, status='confirmed').count(),
        'nights':         qs.filter(status='confirmed').aggregate(t=Sum('nights'))['t'] or 0,
    }
    return render(request, 'dashboard.html', {
        'recent_bookings': qs.order_by('-created_at')[:5],
        'stats': stats,
    })


@login_required
def my_bookings(request):
    status_tabs = [
        ('all', 'All Stays'), ('confirmed', 'Confirmed'),
        ('pending', 'Pending'), ('cancelled', 'Cancelled'),
    ]
    active_tab = request.GET.get('status', 'all')
    qs = Booking.objects.filter(user=request.user).order_by('-created_at')
    if active_tab != 'all':
        qs = qs.filter(status=active_tab)

    return render(request, 'my_bookings.html', {
        'bookings':    qs,
        'status_tabs': status_tabs,
        'active_tab':  active_tab,
    })


@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'booking_detail.html', {'booking': booking})


@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if booking.can_cancel:
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, f'Booking {booking.reference} has been cancelled.')
    else:
        messages.error(request, 'This booking cannot be cancelled at this time.')
    return redirect('my_bookings')


@login_required
def profile(request):
    user        = request.user
    profile_obj, _ = UserProfile.objects.get_or_create(user=user)

    if request.method == 'POST':
        user.first_name = request.POST.get('first_name', user.first_name).strip()
        user.last_name  = request.POST.get('last_name',  user.last_name).strip()
        user.email      = request.POST.get('email',      user.email).strip()
        user.save()

        profile_obj.phone       = request.POST.get('phone', '').strip()
        profile_obj.nationality = request.POST.get('nationality', '').strip()
        profile_obj.preferences = request.POST.get('preferences', '').strip()
        dob = request.POST.get('dob', '')
        if dob:
            from datetime import datetime
            try:
                profile_obj.dob = datetime.strptime(dob, '%Y-%m-%d').date()
            except ValueError:
                pass
        profile_obj.save()
        messages.success(request, 'Your profile has been updated.')
        return redirect('profile')

    return render(request, 'profile.html', {'profile': profile_obj})


# ── ADMIN VIEWS ────────────────────────────────────────────────────────────────

@staff_required
def admin_dashboard(request):
    today   = date.today()
    all_b   = Booking.objects.all()
    pending = all_b.filter(status='pending')
    total_rooms = Room.objects.count()
    occupied    = all_b.filter(checkin__lte=today, checkout__gte=today, status='confirmed').count()

    stats = {
        'total_bookings':  all_b.count(),
        'active_guests':   occupied,
        'monthly_revenue': all_b.filter(
            checkin__gte=today.replace(day=1), status='confirmed'
        ).aggregate(t=Sum('total_price'))['t'] or 0,
        'occupancy': round(occupied / total_rooms * 100) if total_rooms else 0,
    }
    return render(request, 'admin_dashboard.html', {
        'stats':            stats,
        'pending_bookings': pending.order_by('created_at')[:10],
        'pending_count':    pending.count(),
        'recent_bookings':  all_b.order_by('-created_at')[:15],
    })


@staff_required
def admin_bookings(request):
    qs = Booking.objects.select_related('user', 'room').order_by('-created_at')
    q      = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()

    if q:
        qs = qs.filter(
            Q(reference__icontains=q) |
            Q(user__username__icontains=q) |
            Q(user__first_name__icontains=q) |
            Q(user__last_name__icontains=q) |
            Q(room__name__icontains=q)
        )
    if status:
        qs = qs.filter(status=status)

    return render(request, 'admin_bookings.html', {'bookings': qs})


@staff_required
def admin_booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, 'booking_detail.html', {'booking': booking, 'is_admin': True})


@staff_required
def admin_approve_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    booking.status = 'confirmed'
    booking.save()
    messages.success(request, f'Booking {booking.reference} approved.')
    return redirect('admin_bookings')


@staff_required
def admin_reject_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    booking.status = 'cancelled'
    booking.save()
    messages.success(request, f'Booking {booking.reference} rejected.')
    return redirect('admin_bookings')


@staff_required
def admin_rooms(request):
    qs = Room.objects.all().order_by('room_type', 'name')
    room_type = request.GET.get('type', '')
    if room_type:
        qs = qs.filter(room_type__iexact=room_type)
    return render(request, 'admin_rooms.html', {'rooms': qs})


@staff_required
def admin_room_add(request):
    form = RoomForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        room = form.save()
        messages.success(request, f'Room "{room.name}" added.')
        return redirect('admin_rooms')
    return render(request, 'admin_room_form.html', {'form': form, 'room': None})


@staff_required
def admin_room_edit(request, pk):
    room = get_object_or_404(Room, pk=pk)
    form = RoomForm(request.POST or None, request.FILES or None, instance=room)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'Room "{room.name}" updated.')
        return redirect('admin_rooms')
    return render(request, 'admin_room_form.html', {'form': form, 'room': room})


@staff_required
def admin_room_delete(request, pk):
    room = get_object_or_404(Room, pk=pk)
    name = room.name
    room.delete()
    messages.success(request, f'Room "{name}" deleted.')
    return redirect('admin_rooms')


@staff_required
def admin_room_toggle(request, pk):
    room = get_object_or_404(Room, pk=pk)
    room.is_available = not room.is_available
    room.save()
    messages.success(request, f'Room "{room.name}" marked as {"available" if room.is_available else "unavailable"}.')
    return redirect('admin_rooms')


@staff_required
def admin_guests(request):
    qs = User.objects.filter(is_staff=False).order_by('-date_joined')
    q  = request.GET.get('q', '').strip()
    if q:
        qs = qs.filter(
            Q(username__icontains=q) |
            Q(first_name__icontains=q) |
            Q(last_name__icontains=q) |
            Q(email__icontains=q)
        )
    return render(request, 'admin_guests.html', {'guests': qs})


@staff_required
def admin_guest_detail(request, pk):
    guest    = get_object_or_404(User, pk=pk)
    bookings = Booking.objects.filter(user=guest).order_by('-created_at')
    return render(request, 'admin_guest_detail.html', {
        'guest':    guest,
        'bookings': bookings,
        'total_spent': bookings.filter(status='confirmed').aggregate(t=Sum('total_price'))['t'] or 0,
    })
