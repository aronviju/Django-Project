# Mobile Shop Inventory System

A simple web application to manage the mobile phones in a shop's inventory.
Built with **HTML, CSS, JavaScript, Python, Django and SQLite**.

## Features

1. Home page
2. Add a new mobile (Create)
3. View all mobiles in a table (Read)
4. Edit mobile details using a pre-filled form (Update)
5. Delete a mobile (Delete)

Each mobile has: **Model Name, Brand, Colour, Price**.
JavaScript validation makes sure no field is left empty.
After adding, editing or deleting, the user is redirected to the mobile list page.

## Project structure

```
mobileshopproject/
├── manage.py
├── requirements.txt
├── README.md
├── mobileshopproject/          # Project settings folder
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── mobiles/                    # App folder
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── templates/mobiles/
    │   ├── base.html
    │   ├── home.html
    │   ├── add_mobile.html
    │   ├── mobile_list.html
    │   └── edit_mobile.html
    └── static/mobiles/
        ├── css/style.css
        └── js/script.js
```

## How to run (Windows)

Open a terminal inside the `mobileshopproject` folder (the one that contains `manage.py`) and run:

```
py -m venv venv
venv\Scripts\activate
py -m pip install -r requirements.txt
py manage.py makemigrations
py manage.py migrate
py manage.py runserver
```

Then open **http://127.0.0.1:8000/** in your browser.

To stop the server, press `Ctrl + C` in the terminal.

## Pages

| URL | Page |
|-----|------|
| `/` | Home page |
| `/add/` | Add a new mobile |
| `/mobiles/` | View all mobiles |
| `/edit/<id>/` | Edit a mobile |
| `/delete/<id>/` | Delete a mobile (POST) |
| `/admin/` | Django admin (optional) |

## Optional: Django admin

```
py manage.py createsuperuser
```

Then log in at http://127.0.0.1:8000/admin/

## Run the automated tests (optional)

```
py manage.py test
```
