
from app import db


# User Table
class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    password = db.Column(db.String(255), nullable=False)

    # Relationship with Note table
    notes = db.relationship('Note', backref='user', lazy=True,
                            cascade='all, delete-orphan')


# Note Table
class Note(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    content = db.Column(db.Text, nullable=False)

    # Foreign key referencing User table
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'),
                        nullable=False)
