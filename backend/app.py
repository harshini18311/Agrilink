from flask import Flask, request, jsonify
from pymongo import MongoClient
import bcrypt
import jwt
import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = "seminar_secret_key"

# MongoDB connection
client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["seminar_project"]
users = db["users"]

@app.route("/")
def home():
    return "MongoDB Connected Successfully 🚀"

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
import bcrypt
import jwt
import datetime

from config import MONGO_URI, DB_NAME, JWT_SECRET

app = Flask(__name__)
CORS(app)

# MongoDB connection
client = MongoClient(MONGO_URI)
db = client[DB_NAME]
users = db.users

@app.route("/")
def home():
    return jsonify({"message": "AgriLink backend running 🔥"})

# ---------------- REGISTER ----------------
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")  # farmer / buyer

    if users.find_one({"email": email}):
        return jsonify({"error": "User already exists"}), 400

    hashed_pw = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    users.insert_one({
        "name": name,
        "email": email,
        "password": hashed_pw,
        "role": role
    })

    return jsonify({"message": "User registered successfully"}), 201

# ---------------- LOGIN ----------------
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    user = users.find_one({"email": email})
    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    if not bcrypt.checkpw(password.encode("utf-8"), user["password"]):
        return jsonify({"error": "Invalid credentials"}), 401

    token = jwt.encode({
        "user_id": str(user["_id"]),
        "role": user["role"],
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
    }, JWT_SECRET, algorithm="HS256")

    return jsonify({
        "message": "Login successful",
        "token": token,
        "role": user["role"]
    })

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
