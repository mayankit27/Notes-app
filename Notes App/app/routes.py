
from flask import Blueprint, session, redirect, url_for

main = Blueprint('main', __name__)

@main.route('/')
def home():
    # return "Welcome to Flask Authentication!"

    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    return redirect(url_for("notes.index"))

# @main.route('/dashboard')
# def dashboard():

#     if 'user_id' not in session:
#         return redirect(url_for('auth.login'))

#     return f"Welcome {session['user_name']}!"
