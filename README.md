# Supermarket RESTful API

A robust, fully tested RESTful API for a supermarket application, built using **Django** and **Django REST Framework (DRF)**. This project implements clean, scalable backend architecture, structured database relationships, media asset handling, and an automated test suite verifying CRUD operations for all resources.

---

## 🚀 Key Features

* **Comprehensive REST API:** Complete CRUD endpoints for managing `Users`, `Categories`, `Products`, `Carts`, and `CartItems`.
* **Relational Database Design:** Normalised database schema featuring `ForeignKey` constraints with cascading deletes for cart management.
* **Media Asset Handling:** Integrated file upload capability for product images, with dynamic URL resolution.
* **Robust Test Coverage:** 25 integration tests built using DRF's `APITestCase` covering successful and edge cases of CRUD operations.
* **Clean Code Architecture:** Structured routing with `DefaultRouter`, isolated serializers, explicit imports, and PEP 8 alignment.

---

## 🛠️ Tech Stack & Libraries

* **Core Framework:** Python 3.13 + Django 6.0
* **API Development:** Django REST Framework (DRF) 3.17
* **Database:** SQLite 3 (Default relational engine)
* **Image Processing:** Pillow (for handling Product media files)
* **Dependencies Manager:** `venv` + `pip`

---

## 📂 Project Structure

```text
Supermarket-API/
├── supermarket/                  # Django project root
│   ├── api/                      # Main API application
│   │   ├── migrations/           # Database migration history
│   │   ├── admin.py              # Django admin panel registrations
│   │   ├── apps.py               # App configuration metadata
│   │   ├── models.py             # Database schemas (User, Product, Cart, etc.)
│   │   ├── serializers.py        # Model serialization & deserialization logic
│   │   ├── tests.py              # Automated test suite (25 test cases)
│   │   ├── urls.py               # DRF Router-based API endpoints
│   │   └── views.py              # ModelViewsets handling business logic
│   │
│   ├── supermarket/              # Django settings and main routing
│   │   ├── settings.py           # Core settings (database, static, media, DRF)
│   │   └── urls.py               # Main URL configuration (includes api.urls)
│   │
│   ├── manage.py                 # Command line utility for Django tasks
│   └── requirements.txt          # Python project dependencies
└── venv/                         # Local Python Virtual Environment
```

---

## ⚙️ Installation & Local Setup

Follow these steps to set up and run the project locally:

### 1. Clone the Repository
```bash
git clone https://github.com/omartamer002/Supermarket-API.git
cd Supermarket-API
```

### 2. Set Up a Virtual Environment
Create and activate an isolated Python environment to keep dependencies clean:
```bash
python3 -m venv venv

# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
cd supermarket
pip install -r requirements.txt
```

### 4. Run Migrations
Generate the database schema and migrate:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser (Optional)
To access the Django Admin Panel (`http://127.0.0.1:8000/admin/`):
```bash
python manage.py createsuperuser
```

### 6. Run the Development Server
```bash
python manage.py runserver
```
The API will be available at `http://127.0.0.1:8000/api/`.

---

## 🧪 Running the Automated Tests

Automated testing is integrated to ensure endpoint resilience, correct validation, and schema integrity. 25 unit/integration tests cover CRUD actions for every single model.

To run the test suite:
```bash
python manage.py test
```

**Expected output:**
```text
Creating test database for alias 'default'...
.........................
----------------------------------------------------------------------
Ran 25 tests in 6.889s

OK
Destroying test database for alias 'default'...
```

---

## 📖 API Documentation & Endpoints

All endpoints are built dynamically using DRF `ModelViewSet` classes and routed via `DefaultRouter`.

| Resource | HTTP Method | Endpoint | Request Body (JSON / Form-Data) | Status Code |
| :--- | :--- | :--- | :--- | :--- |
| **Users** | `GET` | `/api/users/` | *None* | `200 OK` |
| | `POST` | `/api/users/` | User fields (first_name, last_name, username, password, email, phone, address, city, state, zip_code, country) | `201 Created` |
| | `GET` | `/api/users/<id>/` | *None* | `200 OK` |
| | `PUT`/`PATCH` | `/api/users/<id>/` | Fields to update | `200 OK` |
| | `DELETE` | `/api/users/<id>/` | *None* | `204 No Content` |
| **Categories** | `GET` | `/api/categories/` | *None* | `200 OK` |
| | `POST` | `/api/categories/` | `{"name": "Beverages"}` | `201 Created` |
| | `PUT`/`PATCH` | `/api/categories/<id>/` | `{"name": "New Name"}` | `200 OK` |
| | `DELETE` | `/api/categories/<id>/` | *None* | `204 No Content` |
| **Products** | `GET` | `/api/products/` | *None* | `200 OK` |
| | `POST` | `/api/products/` | Form-Data: (name, description, price, category [ID], image [File]) | `201 Created` |
| | `PUT`/`PATCH` | `/api/products/<id>/` | Fields to update | `200 OK` |
| | `DELETE` | `/api/products/<id>/` | *None* | `204 No Content` |
| **Carts** | `GET` | `/api/carts/` | *None* | `200 OK` |
| | `POST` | `/api/carts/` | `{"user": <user_id>}` | `201 Created` |
| | `DELETE` | `/api/carts/<id>/` | *None* | `204 No Content` |
| **Cart Items** | `GET` | `/api/cartitems/` | *None* | `200 OK` |
| | `POST` | `/api/cartitems/` | `{"cart": <cart_id>, "product": <product_id>, "quantity": <integer>}` | `201 Created` |
| | `PUT`/`PATCH` | `/api/cartitems/<id>/` | `{"quantity": <new_quantity>}` | `200 OK` |
| | `DELETE` | `/api/cartitems/<id>/` | *None* | `204 No Content` |

---

## 🌟 Software Engineering Best Practices Highlighted

* **DRF Routers:** Implemented `DefaultRouter` for automatic URL generation conforming to strict REST guidelines.
* **Separation of Concerns:** Model structures, serialization validation layers, endpoint views, and routing logic are completely isolated.
* **Testing Best Practices:** Used `SimpleUploadedFile` to mock image files in tests without relying on local static assets, ensuring the test suite can run in any CI/CD environment.
* **Safe Development Configs:** Wired media configurations under development checks (`if settings.DEBUG`) to prevent media serving overhead in a production runtime.
