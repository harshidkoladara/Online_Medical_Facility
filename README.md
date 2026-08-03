# Online Medical Facility

A production-ready Django web application designed to connect patients, chemists, and medical professionals into a centralized healthcare ecosystem. Users can search for medicines in real time, locate registered nearby chemists stocking specific drugs, view geocoded store locations, and access a comprehensive pharmaceutical guide.

> [!NOTE]
> **Project Origin:** This application was originally created around **2022** as a final-year student project for someone else for a money.
---


## Overview

### Purpose
Finding essential medicines locally can often be frustrating and time-consuming. **Online Medical Facility** solves this by providing:
1. **Real-time Inventory Matching**: Patients can search for medicines and immediately find registered local chemists that stock them.
2. **Geocoded Chemist Mapping**: Integrates with geocoding APIs to map chemist store addresses dynamically for quick navigation.
3. **Chemist Inventory Management Portal**: Chemists can register, log in, and manage their store's medicine stock (add, update, delete).
4. **Pharmaceutical Medical Guide**: A CSV-powered pharmaceutical database providing indications, dosages, contraindications, cautions, and side effects.
5. **Doctor Directory**: Access a directory of registered specialist medical professionals.

---

## Architecture & Data Flow

```
                     +---------------------------------------+
                     |             Client Browser            |
                     +-------------------+-------------------+
                                         |
                                         v
                     +-------------------+-------------------+
                     |         Django Web Server (WSGI)      |
                     +-------------------+-------------------+
                                         |
         +------------------+------------+------------+-------------------+
         |                  |                         |                   |
         v                  v                         v                   v
 +---------------+  +---------------+        +---------------+   +---------------+
 |  User_Master  |  | Chemist_Master|        |  guide App    |   |  Doctor_Master|
 |  (Auth/Search)|  | (Stock Mgmt)  |        |  (CSV Guide)  |   |  (Directory)  |
 +-------+-------+  +-------+-------+        +-------+-------+   +---------------+
         |                  |                        |
         |                  +-----------+------------+
         |                              |
         v                              v
+------------------+          +-------------------+
| Geopy Geocoder   |          |  med App &        |
| (Nominatim API)  |          |  Medicine Models  |
+------------------+          +---------+---------+
                                        |
                                        v
                              +-------------------+
                              |   SQLite / DB     |
                              +-------------------+
```

### Modular Structure
- **`Online_Medical_Facility/`**: Core Django project configuration, WSGI entrypoint, and central routing.
- **`User_Master/`**: User signup, signin, session management, medicine search, and Geopy integration.
- **`Chemist_Master/`**: Chemist registration, authentication, inventory overview, and stock updates.
- **`med/`**: Medicine models, form definitions, and search listing views.
- **`guide/`**: Pharmaceutical guide database loader (imports and serves `Data.csv`).
- **`Doctor_Master/`**: Doctor profiles and directory listing.

---

## Technologies Used

- **Language**: Python 3.11+
- **Framework**: Django 4.2 LTS
- **Geocoding**: Geopy (Nominatim OpenStreetMap Engine)
- **Database**: SQLite (default, compatible with PostgreSQL / MySQL)
- **Production Server**: Gunicorn
- **Testing**: pytest, pytest-django, Django Test Client
- **Containerization**: Docker, Docker Compose

---

## Configuration

The application uses `python-dotenv` to manage settings via environment variables.

Create a `.env` file in the project root based on `.env.example`:

| Environment Variable | Default Value | Description |
| :--- | :--- | :--- |
| `SECRET_KEY` | `django-insecure-...` | Secret key used for cryptographic signing in production. |
| `DEBUG` | `True` | Toggle debug mode (`True` for dev, `False` for production). |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1,0.0.0.0` | Comma-separated allowed host headers. |
| `GOOGLE_MAPS_API_KEY` | `""` | Optional Google Maps API Key for enhanced map services. |

---

## Installation & Setup

### Option 1: Local Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/Online_Medical_Facility.git
   cd Online_Medical_Facility
   ```

2. **Set Up Virtual Environment**:
   ```bash
   python -m venv .venv
   # On Windows:
   .\.venv\Scripts\activate
   # On Linux/macOS:
   source .venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Start Development Server**:
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```
   Access the app at `http://127.0.0.1:8000/`.

---

### Option 2: Docker Installation

1. **Build Docker Image**:
   ```bash
   docker build -t online_medical_facility .
   ```

2. **Run Docker Container**:
   ```bash
   docker run -d -p 8000:8000 --name medical_app online_medical_facility
   ```

---

### Option 3: Docker Compose (Recommended)

Run the full production stack using Docker Compose:

```bash
docker-compose up --build -d
```

Check running container status:
```bash
docker-compose ps
```

Stop containers:
```bash
docker-compose down
```

---

## Application URL Routes

### User Routes (`/`)
- `GET /` - User Landing Page.
- `GET /signin/`, `POST /signin/` - User Login.
- `GET /signup/`, `POST /signup/` - User Registration.
- `GET /search/`, `POST /search/` - Search medicine stock across chemists.
- `GET /map/` - Direct link to geocoded chemist Google Maps location.

### Chemist Routes (`/chemist/`)
- `GET /chemist/` - Chemist Dashboard.
- `GET /chemist/signin/`, `POST /chemist/signin/` - Chemist Login.
- `GET /chemist/signup/`, `POST /chemist/signup/` - Chemist Account Registration.
- `GET /chemist/Uploaded_Medi/` - View uploaded inventory.
- `GET /chemist/add/`, `POST /chemist/add/` - Add new medicine stock.
- `GET /chemist/update_med/<id>/` - Edit existing medicine record.
- `GET /chemist/delete_med/<id>/` - Remove medicine stock item.

### Medicine Guide Routes (`/guide/`)
- `GET /guide/csv/` - Load and display pharmaceutical guide database.
- `GET /guide/view/<id>/` - Detailed drug profile (indications, side effects, caution).

### Doctor Directory Routes (`/doctor/`)
- `GET /doctor/home/` - List registered specialist doctors.

---

## Testing

Run the automated test suite to ensure system integrity:

```bash
# Run tests with Django test runner
python manage.py test

# Alternatively, run tests with pytest
pytest
```

---

## Directory Structure

```
Online_Medical_Facility/
├── Chemist_Master/       # Chemist authentication and inventory management
├── Doctor_Master/        # Doctor profiles and directory module
├── User_Master/          # Patient registration, authentication, search
├── guide/                # Pharmaceutical reference guide & CSV data loader
│   └── static/           # Contains Data.csv pharmaceutical dataset
├── med/                  # Medicine inventory models and search templates
├── Online_Medical_Facility/ # Project settings, URL routing, WSGI entry
├── upload/               # Media uploads directory
├── Dockerfile            # Production Docker image configuration
├── docker-compose.yml    # Container orchestration file
├── manage.py             # Django management CLI script
├── requirements.txt      # Python dependencies manifest
├── .env.example          # Environment variables template
├── .gitignore            # Git exclusion rules
└── LICENSE               # MIT License
```

---

## Troubleshooting

- **`Nominatim Geocoding Exception`**: Ensure outward internet connectivity is available so `geopy` can reach OpenStreetMap servers.
- **`Database Migration Conflicts`**: Delete `db.sqlite3` and re-run `python manage.py migrate`.
- **`Static Files Not Loading in Docker`**: Run `python manage.py collectstatic` inside the container or volume.

---

## License

Distributed under the [MIT License](LICENSE).
