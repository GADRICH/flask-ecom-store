"""
Order processing and history routes.
"""

from flask import render_template, redirect, url_for, flash, request, session
from flask_login import login_required, current_user
from app import db
from app.orders import orders_bp
from app.models import Order, OrderItem, CartItem, Product
from app.cart.routes import get_cart_items, calculate_cart_total, get_cart_item_count
from datetime import datetime
import secrets

def generate_order_number():
    """
    Generate a unique order number.
    
    Returns:
        String order number
    """
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    random_part = secrets.token_hex(4).upper()
    return f'ORD-{timestamp}-{random_part}'

def create_order_from_cart(user, shipping_info):
    """
    Create an order from the user's cart items.
    
    Args:
        user: User object
        shipping_info: Dictionary with shipping details
    
    Returns:
        Order object
    """
    cart_items = get_cart_items(user)
    
    if not cart_items:
        return None
    
    # Calculate total
    total = calculate_cart_total(user)
    
    # Create order
    order = Order(
        order_number=generate_order_number(),
        user_id=user.id,
        total_amount=total,
        shipping_address=shipping_info['address'],
        shipping_city=shipping_info['city'],
        shipping_postal_code=shipping_info['postal_code'],
        shipping_country=shipping_info['country']
    )
    
    db.session.add(order)
    db.session.flush()  # Get order ID without committing
    
    # Create order items and update stock
    for cart_item in cart_items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=cart_item.product_id,
            quantity=cart_item.quantity,
            price_at_time=cart_item.product.price
        )
        db.session.add(order_item)
        
        # Update product stock
        product = cart_item.product
        product.stock_quantity -= cart_item.quantity
        db.session.add(product)
        
        # Remove cart item
        db.session.delete(cart_item)
    
    db.session.commit()
    return order

def get_user_orders(user_id):
    """
    Get all orders for a specific user.
    
    Args:
        user_id: User ID
    
    Returns:
        List of Order objects
    """
    return Order.query.filter_by(user_id=user_id).order_by(Order.created_at.desc()).all()

@orders_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    """
    Checkout process - create order from cart items.
    """
    cart_items = get_cart_items(current_user)
    
    # Check if cart is empty
    if not cart_items:
        flash('Your cart is empty. Add some items before checking out.', 'warning')
        return redirect(url_for('products.list_products'))
    
    if request.method == 'POST':
        # Process checkout
        shipping_info = {
            'address': request.form.get('address'),
            'city': request.form.get('city'),
            'postal_code': request.form.get('postal_code'),
            'country': request.form.get('country')
        }
        
        # Validate shipping info
        if not all(shipping_info.values()):
            flash('Please fill in all shipping information.', 'danger')
            return render_template('checkout.html', cart_items=cart_items, total=calculate_cart_total(current_user))
        
        # Create order
        order = create_order_from_cart(current_user, shipping_info)
        
        if order:
            flash(f'Order #{order.order_number} placed successfully! Thank you for your purchase.', 'success')
            return redirect(url_for('orders.order_confirmation', order_id=order.id))
        else:
            flash('Error creating order. Please try again.', 'danger')
    
    total = calculate_cart_total(current_user)
    return render_template('checkout.html', cart_items=cart_items, total=total)

@orders_bp.route('/history')
@login_required
def order_history():
    """
    Display user's order history.
    """
    orders = get_user_orders(current_user.id)
    return render_template('order_history.html', orders=orders)

@orders_bp.route('/confirmation/<int:order_id>')
@login_required
def order_confirmation(order_id):
    """
    Display order confirmation page.
    """
    order = Order.query.get_or_404(order_id)
    
    # Verify ownership
    if order.user_id != current_user.id and not current_user.is_admin:
        flash('You do not have permission to view this order.', 'danger')
        return redirect(url_for('index'))
    
    return render_template('order_confirmation.html', order=order)