
from flask import Blueprint, render_template, request, redirect, url_for, flash, session

from app import db
from app.models import User

from werkzeug.security import generate_password_hash, check_password_hash

auth = Blueprint('auth', __name__)


# Registration
@auth.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')

        # Check whether email already exists
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered!")
            return redirect(url_for('auth.register'))

        # Hash password
        hashed_password = generate_password_hash(password)

        # Create new user
        new_user = User(
            name=name,
            email=email,
            password=hashed_password
        )

        # Save user in database
        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful!")
        return redirect(url_for('auth.login'))

    return render_template('register.html')


# Login
@auth.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form.get('email')
        password = request.form.get('password')

        # Find user using email
        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            session['user_id'] = user.id
            session['user_name'] = user.name

            flash("Login successful!")

            return redirect(url_for('notes.index'))

        else:
            flash("Invalid email or password!")

    return render_template('login.html')


# Dashboard
@auth.route('/logout')
def logout():

    session.clear()

    flash("Logged out successfully!")

    return redirect(url_for('auth.login'))
