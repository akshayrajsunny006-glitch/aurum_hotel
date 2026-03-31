"""
hotel/models.py  —  Aurum Hotel data models.
"""

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date
import uuid


class Room(models.Model):
    ROOM_TYPES = [
        ('single',     'Single'),
        ('double',     'Double'),
        ('deluxe',     'Deluxe'),
        ('suite',      'Suite'),
        ('penthouse',  'Penthouse'),
    ]

    BED_TYPES = [
        ('Single', 'Single'),
        ('Double', 'Double'),
        ('Queen',  'Queen'),
        ('Twin',   'Twin'),
        ('King',   'King'),
    ]

    name         = models.CharField(max_length=120)
    room_number  = models.CharField(max_length=10, blank=True)
    room_type    = models.CharField(max_length=20, choices=ROOM_TYPES, default='double')
    floor        = models.PositiveIntegerField(null=True, blank=True)
    bed_type     = models.CharField(max_length=20, choices=BED_TYPES, default='King')
    capacity     = models.PositiveIntegerField(default=2)
    price        = models.DecimalField(max_digits=10, decimal_places=2)
    size_sqft    = models.PositiveIntegerField(null=True, blank=True)
    description  = models.TextField(blank=True)
    image        = models.ImageField(upload_to='rooms/', null=True, blank=True)
    is_available = models.BooleanField(default=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['room_type', 'price']

    def __str__(self):
        return self.name


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending',    'Pending'),
        ('confirmed',  'Confirmed'),
        ('checked_in', 'Checked In'),
        ('checked_out','Checked Out'),
        ('cancelled',  'Cancelled'),
    ]

    reference        = models.CharField(max_length=20, unique=True, default='')
    user             = models.ForeignKey(User, on_delete=models.CASCADE)
    room             = models.ForeignKey(Room, on_delete=models.CASCADE)
    checkin          = models.DateField()
    checkout         = models.DateField()
    guests           = models.PositiveIntegerField(default=1)
    nights           = models.PositiveIntegerField(default=1)
    total_price      = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status           = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    special_requests = models.TextField(blank=True)
    breakfast        = models.BooleanField(default=False)
    airport_transfer = models.BooleanField(default=False)
    spa_package      = models.BooleanField(default=False)
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.reference} — {self.user.username} — {self.room.name}'

    def save(self, *args, **kwargs):
        if not self.reference:
            self.reference = uuid.uuid4().hex[:8].upper()
        super().save(*args, **kwargs)

    @property
    def can_cancel(self):
        """Allow cancellation if check-in is more than 48 hours away."""
        from datetime import timedelta
        return (
            self.status in ('pending', 'confirmed') and
            self.checkin > (date.today() + timedelta(days=2))
        )

    def get_status_display_class(self):
        mapping = {
            'pending':     'status--pending',
            'confirmed':   'status--confirmed',
            'checked_in':  'status--checked-in',
            'checked_out': 'status--confirmed',
            'cancelled':   'status--cancelled',
        }
        return mapping.get(self.status, '')


class UserProfile(models.Model):
    user         = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone        = models.CharField(max_length=20, blank=True)
    nationality  = models.CharField(max_length=60, blank=True)
    dob          = models.DateField(null=True, blank=True)
    preferences  = models.TextField(blank=True)

    def __str__(self):
        return f'Profile — {self.user.username}'


class ContactMessage(models.Model):
    name       = models.CharField(max_length=100)
    email      = models.EmailField()
    phone      = models.CharField(max_length=20, blank=True)
    subject    = models.CharField(max_length=100, blank=True)
    message    = models.TextField()
    arrival    = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read    = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} — {self.subject or "No subject"}'
