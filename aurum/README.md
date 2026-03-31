# Aurum Hotel Booking System

A full-stack Django + MySQL hotel booking management system with a luxury UI.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create MySQL database
mysql -u root -p -e "CREATE DATABASE hotel_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# 3. Set DB credentials (edit hotel_project/settings.py or use env vars)
export DB_NAME=hotel_db
export DB_USER=root
export DB_PASSWORD=yourpassword

# 4. Run migrations
python manage.py migrate

# 5. Create superuser (admin)
python manage.py createsuperuser

# 6. Collect static files
python manage.py collectstatic --noinput

# 7. Run server
python manage.py runserver
```

## Add placeholder images

Place these in `static/img/`:
- `hero.jpg`          1920x1080  Homepage hero
- `lobby.jpg`         800x1000   About section
- `auth-bg.jpg`       900x1200   Login / register visual
- `register-bg.jpg`   900x1200   Register visual
- `about-hero.jpg`    1920x600   About banner
- `about-interior.jpg`800x1000   About interior
- `room-placeholder.jpg`1200x900 Room fallback

## URL Map

| URL                        | Page                  |
|----------------------------|-----------------------|
| /                          | Home                  |
| /rooms/                    | Room listing          |
| /rooms/<id>/               | Room detail           |
| /about/                    | About                 |
| /contact/                  | Contact               |
| /login/                    | Sign in               |
| /register/                 | Register              |
| /dashboard/                | Guest dashboard       |
| /dashboard/bookings/       | My bookings           |
| /dashboard/profile/        | Edit profile          |
| /book/<room_id>/           | Booking form          |
| /manage/                   | Admin dashboard       |
| /manage/bookings/          | Admin: all bookings   |
| /manage/rooms/             | Admin: rooms          |
| /manage/guests/            | Admin: guests         |
| /admin/                    | Django admin          |
