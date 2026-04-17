"""
Orders blueprint initialization.
"""

from flask import Blueprint

# Create the orders blueprint
orders_bp = Blueprint('orders', __name__, url_prefix='/orders')

# Import routes at the bottom to avoid circular imports
from app.orders import routes