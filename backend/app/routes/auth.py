from flask import Blueprint, request, jsonify
from app.models import User
from app import db
from app.schemas import UserLoginSchema, UserSignupSchema
from flask_jwt_extended import create_access_token

auth_bp = Blueprint('auth', __name__)

signup_schema = UserSignupSchema()
login_schema = UserLoginSchema()


@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()

    errors = signup_schema.validate(data)
    if errors:
        return jsonify(errors), 400

    name = data['name']
    email = data['email']
    password = data['password']

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({"message": "User already exists"}), 400

    user = User(name=name, email=email)
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "User created successfully"
    }), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    errors = login_schema.validate(data)
    if errors:
        return jsonify(errors), 400

    email = data['email']
    password = data['password']

    user = User.query.filter_by(email=email).first()

    if not user or not user.check_password(password):
        return jsonify({"message": "Invalid credentials"}), 401

    access_token = create_access_token(identity=str(user.id))

    return jsonify({
        "access_token": access_token,
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
    }), 200



# POST /auth/signup
# POST /auth/login