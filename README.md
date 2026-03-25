# Fahad Auto — Django Website

A premium luxury pre-owned car dealership website for **Fahad Auto Palava**, built with Django.

## Features
- 🏎️ Stunning dark luxury homepage with animated hero, brand marquee, featured cars
- 🔍 Full stock page with filters (brand, fuel, category, search)
- 📋 Individual car detail pages with WhatsApp enquiry
- 🔐 Admin panel to **Add / Edit / Delete** cars with photo upload
- 💬 WhatsApp floating button on every page
- 📱 Mobile responsive

## Setup Instructions

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Apply database migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create a superuser (for admin access)
```bash
python manage.py createsuperuser
```

### 4. Run the development server
```bash
python manage.py runserver
```

### 5. Open in browser
- **Homepage:** http://127.0.0.1:8000/
- **Stock Page:** http://127.0.0.1:8000/stock/
- **Your Custom Admin Panel:** http://127.0.0.1:8000/manage/
- **Django Admin (built-in):** http://127.0.0.1:8000/admin/

## Admin Panel
Log in with your superuser credentials and go to `/manage/` to:
- ✅ Add new cars with photos
- ✅ Edit existing listings
- ✅ Delete cars
- ✅ Mark cars as Featured (shows on homepage)
- ✅ Mark cars as Sold

## Customisation
- Update phone number in `templates/base.html` (search for `919999999999`)
- Update email and addresses in `templates/base.html` footer
- Change `SECRET_KEY` in `fahadauto/settings.py` before going live
- Set `DEBUG = False` for production

## File Structure
```
fahadauto/
├── manage.py
├── requirements.txt
├── fahadauto/          # Project settings
│   ├── settings.py
│   └── urls.py
├── cars/               # Main app
│   ├── models.py       # Car model
│   ├── views.py        # All views
│   ├── urls.py         # URL routes
│   ├── admin.py        # Django admin config
│   └── templates/cars/ # All HTML templates
├── templates/
│   └── base.html       # Base layout (nav, footer)
└── media/              # Uploaded car photos
```
