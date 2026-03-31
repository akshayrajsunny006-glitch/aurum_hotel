"""
hotel/forms.py  —  All forms for the Aurum Hotel system.
"""

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Booking, Room, UserProfile, ContactMessage
from datetime import date


class LoginForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username or email'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=50, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Priya'})
    )
    last_name = forms.CharField(
        max_length=50, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Sharma'})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'priya@example.com'})
    )

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'priyasharma'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget = forms.PasswordInput(
            attrs={'class': 'form-control', 'placeholder': 'Min. 8 characters'}
        )
        self.fields['password2'].widget = forms.PasswordInput(
            attrs={'class': 'form-control', 'placeholder': 'Repeat password'}
        )

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email


class BookingForm(forms.ModelForm):
    class Meta:
        model  = Booking
        fields = ('checkin', 'checkout', 'guests', 'special_requests',
                  'breakfast', 'airport_transfer', 'spa_package')
        widgets = {
            'checkin':          forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'checkout':         forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'guests':           forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'special_requests': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

    def clean(self):
        cleaned = super().clean()
        checkin  = cleaned.get('checkin')
        checkout = cleaned.get('checkout')
        if checkin and checkout:
            if checkin < date.today():
                raise forms.ValidationError('Check-in date cannot be in the past.')
            if checkout <= checkin:
                raise forms.ValidationError('Check-out must be after check-in.')
        return cleaned


class ContactForm(forms.ModelForm):
    class Meta:
        model  = ContactMessage
        fields = ('name', 'email', 'phone', 'subject', 'message', 'arrival')
        widgets = {
            'name':    forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Priya Sharma'}),
            'email':   forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'priya@example.com'}),
            'phone':   forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91 98765 43210'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'arrival': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'subject': forms.Select(
                choices=[
                    ('', 'Select a topic'),
                    ('reservation', 'Reservation Enquiry'),
                    ('event',       'Event / Celebration'),
                    ('corporate',   'Corporate Stay'),
                    ('feedback',    'Feedback'),
                    ('other',       'Other'),
                ],
                attrs={'class': 'form-control'}
            ),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if not name:
            raise forms.ValidationError('Please enter your name.')
        return name


class RoomForm(forms.ModelForm):
    class Meta:
        model  = Room
        fields = ('name', 'room_number', 'room_type', 'floor', 'bed_type',
                  'capacity', 'price', 'size_sqft', 'description',
                  'image', 'is_available')
        widgets = {
            'name':        forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Premier Ocean Suite'}),
            'room_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '101'}),
            'room_type':   forms.Select(attrs={'class': 'form-control'}),
            'floor':       forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'bed_type':    forms.Select(attrs={'class': 'form-control'}),
            'capacity':    forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 10}),
            'price':       forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': 100}),
            'size_sqft':   forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }


class ProfileForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=50, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    last_name = forms.CharField(
        max_length=50, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model  = UserProfile
        fields = ('phone', 'nationality', 'dob', 'preferences')
        widgets = {
            'phone':       forms.TextInput(attrs={'class': 'form-control'}),
            'nationality': forms.TextInput(attrs={'class': 'form-control'}),
            'dob':         forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'preferences': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
