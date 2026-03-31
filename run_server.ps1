$ErrorActionPreference = "Stop"

Set-Location "c:\Users\aksha\Downloads\aurum_hotel\aurum"

Write-Host "Starting Django dev server at http://127.0.0.1:8000/ ..."
python manage.py runserver
