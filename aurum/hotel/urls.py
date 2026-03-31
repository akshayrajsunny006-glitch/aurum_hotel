"""
hotel/urls.py  —  All URL patterns for the Aurum Hotel app.
"""

from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    # ── PUBLIC ────────────────────────────────────────────────────────────────
    path('',                views.home,        name='home'),
    path('rooms/',          views.rooms,       name='rooms'),
    path('rooms/search/',   views.rooms,       name='search_rooms'),
    path('rooms/<int:pk>/', views.room_detail, name='room_detail'),
    path('about/',          views.about,       name='about'),
    path('contact/',        views.contact,     name='contact'),

    # ── AUTH ──────────────────────────────────────────────────────────────────
    path('login/',    views.login_view,    name='login'),
    path('logout/',   views.logout_view,   name='logout'),
    path('register/', views.register_view, name='register'),

    # Password reset (Django built-ins with custom templates)
    path('password-reset/',
         auth_views.PasswordResetView.as_view(
             template_name='password_reset.html',
             email_template_name='password_reset_email.html',
             success_url='/password-reset/done/',
         ),
         name='password_reset'),
    path('password-reset/done/',
         auth_views.PasswordResetDoneView.as_view(
             template_name='password_reset_done.html',
         ),
         name='password_reset_done'),
    path('password-reset/confirm/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='password_reset_confirm.html',
             success_url='/password-reset/complete/',
         ),
         name='password_reset_confirm'),
    path('password-reset/complete/',
         auth_views.PasswordResetCompleteView.as_view(
             template_name='password_reset_complete.html',
         ),
         name='password_reset_complete'),
    path('password-change/',
         auth_views.PasswordChangeView.as_view(
             template_name='password_change.html',
             success_url='/dashboard/profile/',
         ),
         name='password_change'),

    # ── BOOKING FLOW ──────────────────────────────────────────────────────────
    path('book/<int:room_id>/',          views.book_room,       name='book_room'),
    path('booking/<int:pk>/confirm/',    views.booking_confirm, name='booking_confirm'),

    # ── GUEST DASHBOARD ───────────────────────────────────────────────────────
    path('dashboard/',                      views.dashboard,      name='dashboard'),
    path('dashboard/bookings/',             views.my_bookings,    name='my_bookings'),
    path('dashboard/bookings/<int:pk>/',    views.booking_detail, name='booking_detail'),
    path('dashboard/bookings/<int:pk>/cancel/', views.cancel_booking, name='cancel_booking'),
    path('dashboard/profile/',              views.profile,        name='profile'),

    # ── ADMIN (custom panel) ──────────────────────────────────────────────────
    path('manage/',                              views.admin_dashboard,       name='admin_dashboard'),
    path('manage/bookings/',                     views.admin_bookings,        name='admin_bookings'),
    path('manage/bookings/<int:pk>/',            views.admin_booking_detail,  name='admin_booking_detail'),
    path('manage/bookings/<int:pk>/approve/',    views.admin_approve_booking, name='admin_approve_booking'),
    path('manage/bookings/<int:pk>/reject/',     views.admin_reject_booking,  name='admin_reject_booking'),
    path('manage/rooms/',                        views.admin_rooms,           name='admin_rooms'),
    path('manage/rooms/add/',                    views.admin_room_add,        name='admin_room_add'),
    path('manage/rooms/<int:pk>/edit/',          views.admin_room_edit,       name='admin_room_edit'),
    path('manage/rooms/<int:pk>/delete/',        views.admin_room_delete,     name='admin_room_delete'),
    path('manage/rooms/<int:pk>/toggle/',        views.admin_room_toggle,     name='admin_room_toggle'),
    path('manage/guests/',                       views.admin_guests,          name='admin_guests'),
    path('manage/guests/<int:pk>/',              views.admin_guest_detail,    name='admin_guest_detail'),
]
