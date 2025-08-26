from flask import Flask
from flask_cors import CORS
from routes.face_routes import face_bp

app = Flask(__name__)
CORS(app)

# Add a simple root route
@app.route("/")
def home():
    return {
        "message": "Face Recognition API is running!",
        "endpoints": {
            "register": "POST /api/face/register",
            "recognize": "POST /api/face/recognize"
        }
    }


# Register blueprints (routes)
app.register_blueprint(face_bp, url_prefix="/api/face")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
