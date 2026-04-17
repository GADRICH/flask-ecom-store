# Flask E-commerce Project Summary

## Architecture

- Application Factory Pattern
- Blueprints: auth, admin, products, cart, orders
- Flask-SQLAlchemy + Flask-Migrate
- Flask-Login for auth
- Flask-WTF for forms

## Key Files

- `run.py` - Entry point with init-db command
- `config.py` - Configuration classes
- `app/__init__.py` - create_app() factory
- `app/models.py` - User, Product, CartItem, Order, OrderItem

## Helper Functions (important pattern)

- get_cart_items(user)
- calculate_cart_total(user)
- generate_order_number()
- create_order_from_cart()

## Authentication

- First user becomes admin automatically
- Admin credentials: admin@example.com / admin123
- User credentials: user@example.com / user123

## Running the App

1. pip install -r requirements.txt
2. flask init-db (or python run.py init-db)
3. python run.py

## Key Patterns Used

- Extensive use of functions for business logic
- Form validation in separate form classes
- Admin decorator for protected routes
- Pagination for product listing
