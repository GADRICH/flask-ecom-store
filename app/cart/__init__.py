"""
Shopping cart blueprint initialization.
"""

from flask import Blueprint

# Create the cart blueprint
cart_bp = Blueprint('cart', __name__, url_prefix='/cart')

# Import routes at the bottom to avoid circular imports
from app.cart import routes