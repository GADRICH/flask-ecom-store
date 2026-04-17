"""
Authentication routes for login, registration, and logout.
"""

from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user
from app import db
from app.auth import auth_bp
from app.auth.forms import RegistrationForm, LoginForm
from app.models import User

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """
    User registration route.
    GET: Display registration form
    POST: Process registration and create new user
    """
    # Redirect if user is already logged in
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = RegistrationForm()
    
    if form.validate_on_submit():
        # Create new user instance
        user = User(
            username=form.username.data,
            email=form.email.data
        )
        user.set_password(form.password.data)
        
        # Make first user an admin (for demo purposes)
        if User.query.count() == 0:
            user.is_admin = True
        
        # Save user to database
        db.session.add(user)
        db.session.commit()
        
        flash(f'Registration successful! Welcome {user.username}!', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html', form=form, title='Register')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """
    User login route.
    GET: Display login form
    POST: Authenticate user and log them in
    """
    # Redirect if user is already logged in
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = LoginForm()
    
    if form.validate_on_submit():
        # Find user by email
        user = User.query.filter_by(email=form.email.data).first()
        
        # Check if user exists and password is correct
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            flash(f'Welcome back, {user.username}!', 'success')
            
            # Redirect to next page or homepage
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Login failed. Please check your email and password.', 'danger')
    
    return render_template('login.html', form=form, title='Login')

@auth_bp.route('/logout')
def logout():
    """
    User logout route.
    Logs out the current user and redirects to homepage.
    """
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))