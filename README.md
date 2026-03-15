# Django Modular Entity and Mapping API

## Overview

This project implements a Django REST Framework backend that manages Vendors, Products, Courses, Certifications, and their hierarchical mappings.

The system follows a **modular Django architecture**, where every master entity and mapping relationship exists in its own Django app.

All APIs are implemented using **APIView only**, without using ViewSets, GenericAPIView, mixins, or routers.

API documentation is generated using **drf-yasg**, which provides Swagger UI and ReDoc interfaces.

---

# System Structure

The platform models the following hierarchy:

Vendor → Product → Course → Certification

Example relationship:

Vendor: AWS
Product: AWS Cloud
Course: AWS Cloud Practitioner
Certification: AWS Certified Cloud Practitioner (CCP)

Mapping tables connect these entities.

---

# Technologies Used

* Python
* Django
* Django REST Framework
* drf-yasg (Swagger documentation)
* SQLite database

---

# Project Architecture

The project uses a **modular Django architecture** where each module is implemented as a separate Django app.

```
AI_Certs_Vendor_Management

config/
vendor/
product/
course/
certification/

vendor_product_mapping/
product_course_mapping/
course_certification_mapping/

common/

manage.py
requirements.txt
README.md
postman_collection.json
```

Each app contains:

```
models.py
serializers.py
views.py
urls.py
admin.py
```

---

# Database Models

## Master Entities

Each master entity includes:

* id
* name
* code
* description
* is_active
* created_at
* updated_at

Master tables:

* Vendor
* Product
* Course
* Certification

---

## Mapping Entities

Mapping tables connect the master entities.

Mappings include:

* Vendor → Product
* Product → Course
* Course → Certification

Mapping fields include:

* parent foreign key
* child foreign key
* primary_mapping
* is_active
* created_at
* updated_at

---

# Validation Rules Implemented

The system enforces the following validations:

* Required field validation
* Unique code validation
* Duplicate mapping prevention
* Valid foreign key usage
* Single primary mapping per parent entity

Example:

A vendor can have multiple products, but **only one product can be marked as primary**.

---

# API Endpoints

## Vendor

```
GET /api/vendors/
POST /api/vendors/

GET /api/vendors/{id}/
PUT /api/vendors/{id}/
PATCH /api/vendors/{id}/
DELETE /api/vendors/{id}/
```

---

## Product

```
GET /api/products/
POST /api/products/

GET /api/products/{id}/
PUT /api/products/{id}/
PATCH /api/products/{id}/
DELETE /api/products/{id}/
```

---

## Course

```
GET /api/courses/
POST /api/courses/

GET /api/courses/{id}/
PUT /api/courses/{id}/
PATCH /api/courses/{id}/
DELETE /api/courses/{id}/
```

---

## Certification

```
GET /api/certifications/
POST /api/certifications/

GET /api/certifications/{id}/
PUT /api/certifications/{id}/
PATCH /api/certifications/{id}/
DELETE /api/certifications/{id}/
```

---

## Vendor Product Mapping

```
GET /api/vendor-product-mappings/
POST /api/vendor-product-mappings/

GET /api/vendor-product-mappings/{id}/
PUT /api/vendor-product-mappings/{id}/
PATCH /api/vendor-product-mappings/{id}/
DELETE /api/vendor-product-mappings/{id}/
```

Filtering supported:

```
/api/vendor-product-mappings/?vendor_id=1
```

---

## Product Course Mapping

```
GET /api/product-course-mappings/
POST /api/product-course-mappings/

GET /api/product-course-mappings/{id}/
PUT /api/product-course-mappings/{id}/
PATCH /api/product-course-mappings/{id}/
DELETE /api/product-course-mappings/{id}/
```

Filtering supported:

```
/api/product-course-mappings/?product_id=2
```

---

## Course Certification Mapping

```
GET /api/course-certification-mappings/
POST /api/course-certification-mappings/

GET /api/course-certification-mappings/{id}/
PUT /api/course-certification-mappings/{id}/
PATCH /api/course-certification-mappings/{id}/
DELETE /api/course-certification-mappings/{id}/
```

Filtering supported:

```
/api/course-certification-mappings/?course_id=3
```

---

# API Documentation

Swagger UI:

```
http://127.0.0.1:8000/swagger/
```

ReDoc:

```
http://127.0.0.1:8000/redoc/
```

---

# Sample Data

Optional sample data can be generated using:

```
python manage.py seed_data
```

---

# Setup Instructions

## 1. Clone Repository

```
git clone <repository-url>
cd AI_Certs_Vendor_Management
```

---

## 2. Create Virtual Environment

```
python -m venv venv
```

Activate environment:

```
venv\Scripts\activate
```

---

## 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## 4. Run Migrations

```
python manage.py makemigrations
python manage.py migrate
```

---

## 5. Create Admin User

```
python manage.py createsuperuser
```

---

## 6. Run Development Server

```
python manage.py runserver
```

---

# Access Points

Admin panel:

```
http://127.0.0.1:8000/admin
```

Swagger documentation:

```
http://127.0.0.1:8000/swagger/
```

ReDoc documentation:

```
http://127.0.0.1:8000/redoc/
```
