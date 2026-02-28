# 🇷🇼 Rwanda Locations API

A reusable Django package that provides the **complete administrative hierarchy of Rwanda** — Provinces, Districts, Sectors, Cells, and Villages — with built-in REST API endpoints, Django Admin integration, and a one-command data seeder.

> Pre-populated with **14,000+ locations** sourced from Rwanda's official administrative divisions.

---

## ✨ Features

| Feature | Description |
|---|---|
| **5-Level Hierarchy** | Province → District → Sector → Cell → Village |
| **REST API** | Full CRUD endpoints powered by Django REST Framework |
| **Hierarchical Codes** | Auto-generated codes (e.g. `01-03-02-05-01`) for every location |
| **Data Seeding** | One management command to populate your entire database |
| **Admin Panel** | Search, filter, and browse locations in Django Admin |
| **Plug & Play** | Install, configure, migrate, seed — done |

---

## 📦 Installation

Install directly from GitHub:

```bash
pip install git+https://github.com/DamourDev/rwanda-locations-hierarchy-api.git
```

> **Note:** This package requires **Django ≥ 4.0** and **Django REST Framework**.

---

## ⚙️ Configuration

### 1. Add to `INSTALLED_APPS`

```python
# settings.py

INSTALLED_APPS = [
    ...,
    'rest_framework',
    'locations',
]
```

### 2. Run Migrations

```bash
python manage.py migrate
```

### 3. Include the URLs

```python
# urls.py (project-level)

from django.urls import path, include

urlpatterns = [
    ...,
    path('api/locations/', include('locations.urls')),
]
```

---

## 🚀 Usage

### Loading the Data

Populate your database with the full Rwanda administrative hierarchy:

```bash
python manage.py load_locations
```

This command reads the bundled `data.json` file and creates all location records with auto-generated hierarchical codes.

---

## 📡 API Endpoints

Once configured, the following RESTful endpoints are available:

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/locations/provinces/` | List all provinces |
| `GET` | `/api/locations/districts/` | List all districts |
| `GET` | `/api/locations/sectors/` | List all sectors |
| `GET` | `/api/locations/cells/` | List all cells |
| `GET` | `/api/locations/villages/` | List all villages |

> All endpoints support full **CRUD operations** (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) via Django REST Framework's `ModelViewSet`.

### Example Response

```json
GET /api/locations/provinces/

[
  {
    "id": 1,
    "name": "Kigali City",
    "code": "01"
  },
  {
    "id": 2,
    "name": "Southern Province",
    "code": "02"
  }
]
```

---

## 🗂️ Data Structure

The package provides five models connected through foreign key relationships:

```
Province
  └── District
        └── Sector
              └── Cell
                    └── Village
```

### Models

| Model | Fields | Parent |
|---|---|---|
| `Province` | `id`, `name`, `code` | — |
| `District` | `id`, `name`, `code`, `province` | `Province` |
| `Sector` | `id`, `name`, `code`, `district` | `District` |
| `Cell` | `id`, `name`, `code`, `sector` | `Sector` |
| `Village` | `id`, `name`, `code`, `cell` | `Cell` |

### Hierarchical Code Format

Each level appends a zero-padded index to its parent's code:

```
Province:  01
District:  01-03
Sector:    01-03-02
Cell:      01-03-02-05
Village:   01-03-02-05-01
```

---

## 🛠️ Django Admin

All models are registered with enhanced admin classes that include:

- **List display** — code, name, and parent reference
- **Search** — by name or code
- **Filters** — by parent level (e.g. filter districts by province)
- **Ordering** — sorted by hierarchical code

---

## 📁 Project Structure

```
rwanda-locations/
├── locations/
│   ├── models.py          # Province, District, Sector, Cell, Village
│   ├── serializers.py     # DRF serializers for each model
│   ├── views.py           # ModelViewSet for each model
│   ├── urls.py            # Router-based URL configuration
│   ├── admin.py           # Enhanced admin classes
│   ├── data.json          # Pre-populated location dataset
│   └── management/
│       └── commands/
│           └── load_locations.py   # Data seeding command
├── pyproject.toml
└── README.md
```

---

## 📋 Requirements

- Python ≥ 3.8
- Django ≥ 4.0
- Django REST Framework

---

## 👤 Author

**Jean D'Amour NKURUNZIZA**
📧 [nkurunzizajeandamour20@gmail.com](mailto:nkurunzizajeandamour20@gmail.com)

---

## 📄 License

This project is open source. Feel free to use it in your Rwandan-based projects.