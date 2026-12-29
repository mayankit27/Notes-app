
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()


def create_app():

    app = Flask(__name__, instance_relative_config=True)

    os.makedirs(app.instance_path, exist_ok=True)

    app.config.from_object('config.Config')

    # Initialize database
    db.init_app(app)

    # Import models
    from app.models import User, Note

    # Import blueprints
    from app.routes import main
    from app.auth import auth
    from app.notes import notes

    # Register blueprints
    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(notes)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app
