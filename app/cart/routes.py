"""
Shopping cart management routes.
"""

from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.cart import cart_bp
from app.models import CartItem, Product

def get_cart_items(user):
    """
    Helper function to get all cart items for a user.
    
    Args:
        user: User object
    
    Returns:
        List of CartItem objects
    """
    return CartItem.query.filter_by(user_id=user.id).all()

def calculate_cart_total(user):
    """
    Helper function to calculate the total price of all items in cart.
    
    Args:
        user: User object
    
    Returns:
        Float total price
    """
    cart_items = get_cart_items(user)
    total = sum(item.get_subtotal() for item in cart_items)
    return round(total, 2)

def get_cart_item_count(user):
    """
    Helper function to get the total number of items in cart.
    
    Args:
        user: User object
    
    Returns:
        Integer count of items
    """
    cart_items = get_cart_items(user)
    return sum(item.quantity for item in cart_items)

@cart_bp.route('/')
@login_required
def view_cart():
    """
    Display the user's shopping cart.
    """
    cart_items = get_cart_items(current_user)
    total = calculate_cart_total(current_user)
    item_count = get_cart_item_count(current_user)
    
    return render_template('cart.html',
                         cart_items=cart_items,
                         total=total,
                         item_count=item_count)

@cart_bp.route('/add/<int:product_id>')
@login_required
def add_to_cart(product_id):
    """
    Add a product to the user's cart.
    """
    product = Product.query.get_or_404(product_id)
    
    # Check if product is in stock
    if product.stock_quantity <= 0:
        flash('Sorry, this product is out of stock!', 'danger')
        return redirect(url_for('products.product_detail', product_id=product_id))
    
    # Check if product already exists in cart
    cart_item = CartItem.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()
    
    if cart_item:
        # Increase quantity if already in cart
        if cart_item.quantity + 1 <= product.stock_quantity:
            cart_item.quantity += 1
            flash(f'Increased {product.name} quantity in your cart!', 'success')
        else:
            flash(f'Sorry, only {product.stock_quantity} items available in stock!', 'warning')
    else:
        # Add new item to cart
        cart_item = CartItem(
            user_id=current_user.id,
            product_id=product_id,
            quantity=1
        )
        db.session.add(cart_item)
        flash(f'{product.name} added to your cart!', 'success')
    
    db.session.commit()
    return redirect(url_for('cart.view_cart'))

@cart_bp.route('/update/<int:item_id>', methods=['POST'])
@login_required
def update_quantity(item_id):
    """
    Update the quantity of a cart item.
    """
    cart_item = CartItem.query.get_or_404(item_id)
    
    # Verify ownership
    if cart_item.user_id != current_user.id:
        flash('You do not have permission to modify this cart item.', 'danger')
        return redirect(url_for('cart.view_cart'))
    
    new_quantity = int(request.form.get('quantity', 1))
    
    if new_quantity <= 0:
        # Remove item if quantity is zero or negative
        db.session.delete(cart_item)
        flash('Item removed from cart.', 'info')
    else:
        # Check stock availability
        if new_quantity <= cart_item.product.stock_quantity:
            cart_item.quantity = new_quantity
            flash('Cart updated successfully!', 'success')
        else:
            flash(f'Sorry, only {cart_item.product.stock_quantity} items available in stock!', 'warning')
    
    db.session.commit()
    return redirect(url_for('cart.view_cart'))

@cart_bp.route('/remove/<int:item_id>')
@login_required
def remove_from_cart(item_id):
    """
    Remove an item from the cart.
    """
    cart_item = CartItem.query.get_or_404(item_id)
    
    # Verify ownership
    if cart_item.user_id != current_user.id:
        flash('You do not have permission to modify this cart item.', 'danger')
        return redirect(url_for('cart.view_cart'))
    
    product_name = cart_item.product.name
    db.session.delete(cart_item)
    db.session.commit()
    
    flash(f'{product_name} removed from your cart.', 'info')
    return redirect(url_for('cart.view_cart'))