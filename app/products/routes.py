"""
Product browsing and searching routes.
"""

from flask import render_template, request, current_app
from app.products import products_bp
from app.models import Product

@products_bp.route('/')
def list_products():
    """
    Display all products with pagination and search/filter functionality.
    """
    # Get query parameters
    page = request.args.get('page', 1, type=int)
    search_query = request.args.get('search', '')
    category_filter = request.args.get('category', '')
    
    # Start with base query
    query = Product.query
    
    # Apply search filter if provided
    if search_query:
        query = query.filter(Product.name.contains(search_query) | 
                            Product.description.contains(search_query))
    
    # Apply category filter if provided
    if category_filter:
        query = query.filter_by(category=category_filter)
    
    # Get unique categories for filter dropdown
    categories = Product.query.with_entities(Product.category).distinct().all()
    categories = [cat[0] for cat in categories]
    
    # Paginate results
    per_page = current_app.config['PRODUCTS_PER_PAGE']
    pagination = query.order_by(Product.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    products = pagination.items
    
    return render_template('product_list.html',
                         products=products,
                         pagination=pagination,
                         search_query=search_query,
                         category_filter=category_filter,
                         categories=categories,
                         admin_view=False)

@products_bp.route('/<int:product_id>')
def product_detail(product_id):
    """
    Display detailed information about a specific product.
    """
    product = Product.query.get_or_404(product_id)
    return render_template('product_detail.html', product=product)