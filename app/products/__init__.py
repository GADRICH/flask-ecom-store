"""
Products blueprint initialization.
"""

from flask import Blueprint

# Create the products blueprint
products_bp = Blueprint('products', __name__, url_prefix='/products')

# Import routes at the bottom to avoid circular imports
from app.products import routes