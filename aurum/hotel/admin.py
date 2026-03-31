"""
hotel/admin.py  —  Django admin registration for Aurum models.
"""

from django.contrib import admin
from .models import Room, Booking, UserProfile, ContactMessage


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display  = ('name', 'room_number', 'room_type', 'capacity', 'price', 'is_available')
    list_filter   = ('room_type', 'is_available', 'bed_type')
    search_fields = ('name', 'room_number', 'description')
    list_editable = ('is_available', 'price')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display  = ('reference', 'user', 'room', 'checkin', 'checkout', 'total_price', 'status')
    list_filter   = ('status', 'checkin')
    search_fields = ('reference', 'user__username', 'room__name')
    list_editable = ('status',)
    raw_id_fields = ('user', 'room')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display  = ('user', 'phone', 'nationality')
    search_fields = ('user__username', 'user__email', 'phone')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display  = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter   = ('is_read', 'subject')
    search_fields = ('name', 'email', 'message')
    list_editable = ('is_read',)
