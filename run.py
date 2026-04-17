"""
Application entry point.
Run this file to start the Flask development server.
"""

from app import create_app, db
from app.models import User, Product
import os

# Create the Flask application instance
app = create_app(os.environ.get('FLASK_CONFIG') or 'default')

# Create a CLI command to initialize the database
@app.cli.command('init-db')
def init_db():
    """Initialize the database with sample data."""
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Tables created successfully!")
        
        # Check if we need to add sample data
        if User.query.count() == 0:
            # Create admin user
            admin = User(
                username='admin',
                email='admin@example.com',
                is_admin=True
            )
            admin.set_password('admin123')
            db.session.add(admin)
            
            # Create regular user
            user = User(
                username='user',
                email='user@example.com',
                is_admin=False
            )
            user.set_password('user123')
            db.session.add(user)
            
            # Create sample products
            sample_products = [
                Product(
                    name='Laptop Pro',
                    description='High-performance laptop with 16GB RAM and 512GB SSD. Perfect for developers and creatives.',
                    price=1299.99,
                    stock_quantity=10,
                    category='Electronics',
                    image_url='https://via.placeholder.com/300x200?text=Laptop'
                ),
                Product(
                    name='Wireless Headphones',
                    description='Noise-cancelling wireless headphones with 30-hour battery life. Crystal clear sound quality.',
                    price=199.99,
                    stock_quantity=25,
                    category='Electronics',
                    image_url='https://via.placeholder.com/300x200?text=Headphones'
                ),
                Product(
                    name='Smart Watch',
                    description='Track your fitness, receive notifications, and monitor your health with this smart watch.',
                    price=249.99,
                    stock_quantity=15,
                    category='Electronics',
                    image_url='https://via.placeholder.com/300x200?text=Smart+Watch'
                ),
                Product(
                    name='Coffee Mug',
                    description='Ceramic coffee mug with heat-resistant handle. Perfect for your morning coffee.',
                    price=12.99,
                    stock_quantity=50,
                    category='Home',
                    image_url='https://via.placeholder.com/300x200?text=Mug'
                ),
            ]
            
            for product in sample_products:
                db.session.add(product)
            
            db.session.commit()
            print("✅ Database initialized with sample data!")
            print("\n🔐 Login Credentials:")
            print("   Admin: admin@example.com / admin123")
            print("   User: user@example.com / user123")
        else:
            print("Database already contains data. Skipping sample data creation.")

if __name__ == '__main__':
    # Run the application
    app.run(debug=True, host='0.0.0.0', port=5000)