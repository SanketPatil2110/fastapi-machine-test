# FastAPI Machine Test

## Project Overview
This project implements REST APIs for managing **Categories** and **Products** using FastAPI, SQLAlchemy, and MySQL.

The application follows a **One-to-Many relationship**:

- One Category → Multiple Products
- Each Product belongs to one Category

The project implements:

1. Server-side pagination for listing APIs
2. Fetching a product by ID returns:
   - Product details
   - Associated category details

---

# Technology Stack

- Python
- FastAPI
- SQLAlchemy
- MySQL
- Uvicorn

---

# Project Structure

```
fastapi_machine_test
│
├── app
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── routers
│        ├── category.py
│        └── product.py
│
├── requirements.txt
└── README.md
```

---

# Steps to Run the Application

## Step 1: Clone the Repository

```
git clone <repository_url>
cd fastapi_machine_test
```

---

## Step 2: Create Virtual Environment

```
python -m venv venv
```

Activate the environment:

Windows

```
venv\Scripts\activate
```

Linux / Mac

```
source venv/bin/activate
```

---

## Step 3: Install Dependencies

```
pip install -r requirements.txt
```

---

## Step 4: Setup MySQL Database

Create a database in MySQL:

```
CREATE DATABASE fastapi_test;
```

---

## Step 5: Configure Database Connection

Open `database.py` and update:

```
DATABASE_URL = "mysql+pymysql://username:password@localhost/fastapi_test"
```

Example:

```
DATABASE_URL = "mysql+pymysql://root:pass%40123@localhost/fastapi_test"
```

---

## Step 6: Run the Server

Start the FastAPI application using Uvicorn:

```
uvicorn app.main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

# Database Design

## Categories Table

| Column | Type | Description |
|------|------|------|
| id | INT | Primary Key |
| name | VARCHAR(100) | Category name |

SQL:

```
CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);
```

---

## Products Table

| Column | Type | Description |
|------|------|------|
| id | INT | Primary Key |
| name | VARCHAR(100) | Product name |
| price | INT | Product price |
| category_id | INT | Foreign key referencing categories |

SQL:

```
CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price INT NOT NULL,
    category_id INT,
    FOREIGN KEY (category_id) REFERENCES categories(id)
);
```

Relationship:

```
Category (1) ----------- (Many) Product
```

---

# API Endpoints

## Category APIs

### Add Category

POST /api/categories

Request:

```
{
  "name": "Sports"
}
```

---

### Fetch Categories (Pagination)

GET /api/categories?page=1

---

### Fetch Category by ID

GET /api/categories/{id}

Example:

GET /api/categories/1

---

### Update Category

PUT /api/categories/{id}

Example:

PUT /api/categories/1

Request:

```
{
  "name": "Electric Appliances"
}
```

---

### Delete Category

DELETE /api/categories/{id}

Example:

DELETE /api/categories/5

---

# Product APIs

### Add Product

POST /api/products

Request:

```
{
  "name": "iPhone 15",
  "price": 80000,
  "category_id": 1
}
```

---

### Fetch Products (Pagination)

GET /api/products?page=1

---

### Fetch Product by ID

GET /api/products/{id}

Example:

GET /api/products/2

Response includes category details.

---

### Update Product

PUT /api/products/{id}

Example:

PUT /api/products/1

Request:

```
{
  "category_id": 1,
  "name": "Iphone 16",
  "price": 40000
}
```

---

### Delete Product

DELETE /api/products/{id}

Example:

DELETE /api/products/1

---

# Testing APIs

You can test APIs using:

- FastAPI Swagger UI
- Postman

Swagger URL:

```
http://127.0.0.1:8000/docs
```

---

# Features Implemented

- Category CRUD operations
- Product CRUD operations
- One-to-Many relationship
- Server-side pagination
- Product response includes category details
