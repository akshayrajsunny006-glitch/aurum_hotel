"""
hotel/migrations/0001_initial.py
Generated migration for Room, Booking, UserProfile, ContactMessage.
"""

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Room',
            fields=[
                ('id',          models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name',        models.CharField(max_length=120)),
                ('room_number', models.CharField(blank=True, max_length=10)),
                ('room_type',   models.CharField(choices=[('single','Single'),('double','Double'),('deluxe','Deluxe'),('suite','Suite'),('penthouse','Penthouse')], default='double', max_length=20)),
                ('floor',       models.PositiveIntegerField(blank=True, null=True)),
                ('bed_type',    models.CharField(choices=[('Single','Single'),('Double','Double'),('Queen','Queen'),('Twin','Twin'),('King','King')], default='King', max_length=20)),
                ('capacity',    models.PositiveIntegerField(default=2)),
                ('price',       models.DecimalField(decimal_places=2, max_digits=10)),
                ('size_sqft',   models.PositiveIntegerField(blank=True, null=True)),
                ('description', models.TextField(blank=True)),
                ('image',       models.ImageField(blank=True, null=True, upload_to='rooms/')),
                ('is_available',models.BooleanField(default=True)),
                ('created_at',  models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ['room_type', 'price']},
        ),
        migrations.CreateModel(
            name='Booking',
            fields=[
                ('id',               models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('reference',        models.CharField(default='', max_length=20, unique=True)),
                ('user',             models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
                ('room',             models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='hotel.room')),
                ('checkin',          models.DateField()),
                ('checkout',         models.DateField()),
                ('guests',           models.PositiveIntegerField(default=1)),
                ('nights',           models.PositiveIntegerField(default=1)),
                ('total_price',      models.DecimalField(decimal_places=2, default=0, max_digits=12)),
                ('status',           models.CharField(choices=[('pending','Pending'),('confirmed','Confirmed'),('checked_in','Checked In'),('checked_out','Checked Out'),('cancelled','Cancelled')], default='pending', max_length=20)),
                ('special_requests', models.TextField(blank=True)),
                ('breakfast',        models.BooleanField(default=False)),
                ('airport_transfer', models.BooleanField(default=False)),
                ('spa_package',      models.BooleanField(default=False)),
                ('created_at',       models.DateTimeField(auto_now_add=True)),
                ('updated_at',       models.DateTimeField(auto_now=True)),
            ],
            options={'ordering': ['-created_at']},
        ),
        migrations.CreateModel(
            name='UserProfile',
            fields=[
                ('id',          models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('user',        models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='profile', to=settings.AUTH_USER_MODEL)),
                ('phone',       models.CharField(blank=True, max_length=20)),
                ('nationality', models.CharField(blank=True, max_length=60)),
                ('dob',         models.DateField(blank=True, null=True)),
                ('preferences', models.TextField(blank=True)),
            ],
        ),
        migrations.CreateModel(
            name='ContactMessage',
            fields=[
                ('id',         models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name',       models.CharField(max_length=100)),
                ('email',      models.EmailField()),
                ('phone',      models.CharField(blank=True, max_length=20)),
                ('subject',    models.CharField(blank=True, max_length=100)),
                ('message',    models.TextField()),
                ('arrival',    models.DateField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('is_read',    models.BooleanField(default=False)),
            ],
            options={'ordering': ['-created_at']},
        ),
    ]
