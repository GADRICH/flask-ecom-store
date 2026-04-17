# 🛍️ Flask E-Commerce Store (Bootstrap Version)

A complete, production-ready e-commerce web application built with Flask and Bootstrap 5.

## ✨ Features

### 👤 Authentication

- User registration and login with password hashing

- Session management with Flask-Login

- Role-based access control (Admin vs Regular user)

- Remember me functionality

### 🛒 Shopping Features

- Product browsing with search and category filters

- Product detail pages with stock status

- Shopping cart with quantity updates

- Secure checkout process

- Order history and order confirmation

### 👑 Admin Panel

- Dashboard with statistics

- Complete product management (CRUD operations)

- View and manage all orders

- User management with role assignment

### 💰 Currency

- \*\*Nigerian Naira (₦)\*\* as default currency

- Easy to switch to other currencies

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher

- pip (Python package manager)

### Installation Steps

#### 1. Clone the Repository

```bash

git clone https://github.com/YOUR\_USERNAME/flask-ecommerce-store.git

cd flask-ecommerce-store



\#### 2. Create Virtual Environment

\# Windows

python -m venv venv

venv\\Scripts\\activate



\# macOS/Linux

python3 -m venv venv

source venv/bin/activate



\#### 3. Install Dependencies

pip install -r requirements.txt



\#### 4. Initialize Database

python init\_db.py



\#### 5. Run the Application

python run.py



\#### 6. Access the Store

Open your browser and navigate to: http://localhost:5000



\#### 7.🔐 Login Credentials

Role	Email	Password

Admin	admin@example.com	admin123

Regular User	user@example.com	user123



\#### 8.📁 Project Structure

flask-ecommerce-store/

├── app/

│   ├── auth/           # Authentication routes and forms

│   ├── admin/          # Admin panel routes

│   ├── products/       # Product browsing

│   ├── cart/           # Shopping cart

│   ├── orders/         # Order processing

│   ├── templates/      # HTML templates

│   ├── static/         # CSS files

│   └── models.py       # Database models

├── config.py           # Configuration settings

├── run.py             # Application entry point

├── init\_db.py         # Database initialization

└── requirements.txt   # Python dependencies



\#### 9.🛠️ Technology Stack

Backend: Flask 2.2.5



Database: SQLite



ORM: SQLAlchemy 2.0+



Authentication: Flask-Login



Forms: Flask-WTF



Frontend: Bootstrap 5



Icons: Font Awesome 6



\#### 10. Troubleshooting

\# Issue: ModuleNotFoundError

pip install -r requirements.txt



\# Issue: Database errors

rm instance/ecommerce.db  # Windows: del instance\\ecommerce.db

python init\_db.py



\# Issue: Port 5000 already in use

python run.py --port=5001



\#### 10. 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.



\#### 11. 📝 License

MIT License

Copyright (c) 2026 [Ozoeze Richard]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files...



\#### 12. 🌟 Show Your Support

Give a ⭐️ if this project helped you!



\#### 13. 🎨 Other Versions

This project has two variants:



Bootstrap Version (this branch) - Classic, component-based UI



Tailwind CSS Version - Modern, utility-first CSS



Check the tailwind-version branch for the Tailwind variant!

\#### AUTHOR
Ozoeze Richard



```
