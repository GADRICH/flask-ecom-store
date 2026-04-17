"""
Admin routes for managing products, orders, and users.
Requires admin privileges.
"""

from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.admin import admin_bp
from app.admin.forms import ProductForm
from app.models import Product, Order, User

def admin_required(f):
    """
    Decorator to check if current user is an admin.
    """
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('You do not have permission to access this page.', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """
    Admin dashboard showing statistics and quick links.
    """
    # Get statistics for dashboard
    total_products = Product.query.count()
    total_orders = Order.query.count()
    total_users = User.query.count()
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(10).all()
    
    return render_template('admin_dashboard.html',
                         title='Admin Dashboard',
                         total_products=total_products,
                         total_orders=total_orders,
                         total_users=total_users,
                         recent_orders=recent_orders)

@admin_bp.route('/products')
@login_required
@admin_required
def list_products():
    """
    List all products with admin controls.
    """
    products = Product.query.order_by(Product.created_at.desc()).all()
    return render_template('product_list.html', products=products, admin_view=True)

@admin_bp.route('/product/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_product():
    """
    Add a new product to the database.
    """
    form = ProductForm()
    
    if form.validate_on_submit():
        # Create new product
        product = Product(
            name=form.name.data,
            description=form.description.data,
            price=form.price.data,
            stock_quantity=form.stock_quantity.data,
            category=form.category.data,
            image_url=form.image_url.data or '/static/default-product.jpg'
        )
        
        db.session.add(product)
        db.session.commit()
        
        flash(f'Product "{product.name}" has been added successfully!', 'success')
        return redirect(url_for('admin.list_products'))
    
    return render_template('product_form.html', form=form, title='Add Product')

@admin_bp.route('/product/edit/<int:product_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_product(product_id):
    """
    Edit an existing product.
    """
    product = Product.query.get_or_404(product_id)
    form = ProductForm(obj=product)
    
    if form.validate_on_submit():
        # Update product fields
        product.name = form.name.data
        product.description = form.description.data
        product.price = form.price.data
        product.stock_quantity = form.stock_quantity.data
        product.category = form.category.data
        if form.image_url.data:
            product.image_url = form.image_url.data
        
        db.session.commit()
        
        flash(f'Product "{product.name}" has been updated!', 'success')
        return redirect(url_for('admin.list_products'))
    
    return render_template('product_form.html', form=form, product=product, title='Edit Product')

@admin_bp.route('/product/delete/<int:product_id>')
@login_required
@admin_required
def delete_product(product_id):
    """
    Delete a product from the database.
    """
    product = Product.query.get_or_404(product_id)
    product_name = product.name
    
    db.session.delete(product)
    db.session.commit()
    
    flash(f'Product "{product_name}" has been deleted.', 'info')
    return redirect(url_for('admin.list_products'))

@admin_bp.route('/orders')
@login_required
@admin_required
def list_orders():
    """
    View all orders in the system.
    """
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template('admin_orders.html', orders=orders, title='All Orders')

@admin_bp.route('/users')
@login_required
@admin_required
def list_users():
    """
    View and manage all users.
    """
    users = User.query.all()
    return render_template('admin_users.html', users=users, title='User Management')


@admin_bp.route('/user/<int:user_id>/toggle-admin')
@login_required
@admin_required
def toggle_admin(user_id):
    """
    Toggle admin status for a user.
    """
    user = User.query.get_or_404(user_id)
    
    # Prevent changing your own admin status
    if user.id == current_user.id:
        flash('You cannot modify your own admin privileges!', 'warning')
        return redirect(url_for('admin.list_users'))
    
    # Toggle admin status
    user.is_admin = not user.is_admin
    db.session.commit()
    
    status = "granted" if user.is_admin else "revoked"
    flash(f'Admin privileges {status} for {user.username}!', 'success')
    
    return redirect(url_for('admin.list_users'))

@admin_bp.route('/user/<int:user_id>/delete')
@login_required
@admin_required
def delete_user(user_id):
    """
    Delete a user (admin only).
    """
    user = User.query.get_or_404(user_id)
    
    # Prevent deleting yourself
    if user.id == current_user.id:
        flash('You cannot delete your own account!', 'warning')
        return redirect(url_for('admin.list_users'))
    
    username = user.username
    db.session.delete(user)
    db.session.commit()
    
    flash(f'User {username} has been deleted!', 'success')
    return redirect(url_for('admin.list_users'))