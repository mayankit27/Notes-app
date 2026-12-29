
from flask import Blueprint, render_template, request, redirect, url_for, flash, session

from app import db
from app.models import Note

notes = Blueprint('notes', __name__)


# Check whether user is logged in
def login_required():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    return None


# CREATE + READ NOTES
@notes.route('/notes', methods=['GET', 'POST'])
def index():

    auth_check = login_required()

    if auth_check:
        return auth_check

    if request.method == 'POST':

        title = request.form.get('title')
        content = request.form.get('content')

        if not title or not content:
            flash("Title and content are required!")
            return redirect(url_for('notes.index'))

        new_note = Note(
            title=title,
            content=content,
            user_id=session['user_id']
        )

        db.session.add(new_note)
        db.session.commit()

        flash("Note created successfully!")

        return redirect(url_for('notes.index'))

    # Fetch only logged-in user's notes
    all_notes = Note.query.filter_by(
        user_id=session['user_id']
    ).order_by(Note.id.desc()).all()

    return render_template('notes.html', notes=all_notes)


# UPDATE NOTE
@notes.route('/notes/<int:note_id>/edit', methods=['GET', 'POST'])
def edit(note_id):

    auth_check = login_required()

    if auth_check:
        return auth_check

    # Find note belonging to logged-in user
    note = Note.query.filter_by(
        id=note_id,
        user_id=session['user_id']
    ).first_or_404()

    if request.method == 'POST':

        title = request.form.get('title')
        content = request.form.get('content')

        if not title or not content:
            flash("Title and content are required!")
            return redirect(url_for('notes.edit', note_id=note.id))

        note.title = title
        note.content = content

        db.session.commit()

        flash("Note updated successfully!")

        return redirect(url_for('notes.index'))

    return render_template('edit_note.html', note=note)


# DELETE NOTE
@notes.route('/notes/<int:note_id>/delete', methods=['POST'])
def delete(note_id):

    auth_check = login_required()

    if auth_check:
        return auth_check

    note = Note.query.filter_by(
        id=note_id,
        user_id=session['user_id']
    ).first_or_404()

    db.session.delete(note)
    db.session.commit()

    flash("Note deleted successfully!")

    return redirect(url_for('notes.index'))
