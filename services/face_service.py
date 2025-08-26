import os
import pickle
import numpy as np
import face_recognition
from werkzeug.utils import secure_filename

DATA_DIR = "data"
STUDENTS_DIR = os.path.join(DATA_DIR, "students")
ENCODINGS_FILE = os.path.join(DATA_DIR, "encodings.pkl")

# Load encodings if available
if os.path.exists(ENCODINGS_FILE):
    with open(ENCODINGS_FILE, "rb") as f:
        known_encodings, known_names = pickle.load(f)
else:
    known_encodings, known_names = [], []

def save_encodings():
    with open(ENCODINGS_FILE, "wb") as f:
        pickle.dump((known_encodings, known_names), f)

def register_student(image_file, name):
    os.makedirs(STUDENTS_DIR, exist_ok=True)
    
    filename = secure_filename(name + ".jpg")
    path = os.path.join(STUDENTS_DIR, filename)
    image_file.save(path)

    image = face_recognition.load_image_file(path)
    encodings = face_recognition.face_encodings(image)
    
    if len(encodings) == 0:
        return {"error": "No face found in the image"}

    known_encodings.append(encodings[0])
    known_names.append(name)
    save_encodings()

    return {"message": f"Student {name} registered successfully"}

def recognize_face(image_file):
    image = face_recognition.load_image_file(image_file)
    encodings = face_recognition.face_encodings(image)

    if len(encodings) == 0:
        return {"error": "No face detected"}

    encoding = encodings[0]
    matches = face_recognition.compare_faces(known_encodings, encoding)
    face_distances = face_recognition.face_distance(known_encodings, encoding)

    if True in matches:
        match_index = np.argmin(face_distances)
        name = known_names[match_index]
        return {"match": True, "name": name}
    else:
        return {"match": False, "message": "Unknown face"}
