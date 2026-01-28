from flask import Blueprint, request, jsonify, session
from models import Note
from extensions import db

notes_bp = Blueprint("notes", __name__, url_prefix="/notes")

def login_required():
    return "user_id" in session

@notes_bp.route("", methods=["GET"])
def get_notes():
    if not login_required():
        return jsonify([])

    notes = Note.query.filter_by(user_id=session["user_id"]).order_by(Note.created_at.desc()).all()

    return jsonify([
        {
            "id": n.id,
            "title": n.title,
            "content": n.content,
            "tag": n.tag,
            "date": n.created_at.strftime("%d-%m-%Y %H:%M")
        } for n in notes
    ])


@notes_bp.route("", methods=["POST"])
def create_note():
    if not login_required():
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json()

    note = Note(
        title=data["title"],
        content=data["content"],
        tag=data["tag"],
        user_id=session["user_id"]
    )

    db.session.add(note)
    db.session.commit()
    return jsonify({"success": True})


@notes_bp.route("/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    note = Note.query.filter_by(id=note_id, user_id=session["user_id"]).first_or_404()
    db.session.delete(note)
    db.session.commit()
    return jsonify({"success": True})
