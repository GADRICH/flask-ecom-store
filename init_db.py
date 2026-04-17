from app import create_app, db
from app.models import User, Product

app = create_app()

with app.app_context():
    # Create all tables
    db.create_all()
    print("✓ Tables created successfully")
    
    # Add sample data if database is empty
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
        products = [
            Product(
                name='Laptop Pro',
                description='High-performance laptop with 16GB RAM and 512GB SSD',
                price=1299.99,
                stock_quantity=10,
                category='Electronics',
                image_url='https://via.placeholder.com/300x200?text=Laptop'
            ),
            Product(
                name='Wireless Headphones',
                description='Noise-cancelling headphones with 30-hour battery life',
                price=199.99,
                stock_quantity=25,
                category='Electronics',
                image_url='https://via.placeholder.com/300x200?text=Headphones'
            ),
            Product(
                name='Smart Watch',
                description='Track fitness and monitor health',
                price=249.99,
                stock_quantity=15,
                category='Electronics',
                image_url='https://via.placeholder.com/300x200?text=Smart+Watch'
            ),
            Product(
                name='Coffee Mug',
                description='Ceramic coffee mug with heat-resistant handle',
                price=12.99,
                stock_quantity=50,
                category='Home',
                image_url='https://via.placeholder.com/300x200?text=Mug'
            ),
            Product(
                name='Desk Lamp',
                description='LED desk lamp with adjustable brightness',
                price=39.99,
                stock_quantity=30,
                category='Home',
                image_url='https://via.placeholder.com/300x200?text=Lamp'
            ),
            Product(
                name='Backpack',
                description='Water-resistant backpack with laptop compartment',
                price=59.99,
                stock_quantity=20,
                category='Accessories',
                image_url='https://via.placeholder.com/300x200?text=Backpack'
            ),
        ]
        
        for product in products:
            db.session.add(product)
        
        db.session.commit()
        
        print("\n✓ Sample data added successfully!")
        print("\n" + "="*50)
        print("🔐 LOGIN CREDENTIALS:")
        print("="*50)
        print("Admin User:")
        print("  Email: admin@example.com")
        print("  Password: admin123")
        print("\nRegular User:")
        print("  Email: user@example.com")
        print("  Password: user123")
        print("="*50)
    else:
        print("✓ Database already contains data")
    
    print("\n✅ Database initialization complete!")
