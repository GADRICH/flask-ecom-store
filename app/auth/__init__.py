"""
Authentication blueprint initialization.
"""

from flask import Blueprint

# Create the authentication blueprint
auth_bp = Blueprint('auth', __name__)

# Import routes at the bottom to avoid circular imports
from app.auth import routes