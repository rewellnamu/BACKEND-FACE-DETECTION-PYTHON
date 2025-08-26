from flask import Blueprint, request, jsonify
from services.face_service import register_student, recognize_face

face_bp = Blueprint("face", __name__)

# Register a new student face
@face_bp.route("/register", methods=["POST"])
def register():
    if "image" not in request.files or "name" not in request.form:
        return jsonify({"error": "Image and name are required"}), 400
    
    image = request.files["image"]
    name = request.form["name"]
    result = register_student(image, name)
    return jsonify(result)

# Recognize uploaded face
@face_bp.route("/recognize", methods=["POST"])
def recognize():
    if "image" not in request.files:
        return jsonify({"error": "Image is required"}), 400
    
    image = request.files["image"]
    result = recognize_face(image)
    return jsonify(result)
