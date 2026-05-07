from flask import Blueprint, request, jsonify
from werkzeug.security import check_password_hash, generate_password_hash
from flask_jwt_extended import create_access_token
from ..extensions import db
from ..models.user import User
from ..utils.validators import validate_registration_data, validate_login_data

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


@auth_bp.route('/register', methods=['POST'])
def register():
    payload = request.get_json() or {}
    errors = validate_registration_data(payload)
    if errors:
        return jsonify({'errors': errors}), 400

    if User.query.filter((User.email == payload['email']) | (User.username == payload['username'])).first():
        return jsonify({'message': 'User with provided email or username already exists.'}), 409

    user = User(
        username=payload['username'],
        email=payload['email'],
        password_hash=generate_password_hash(payload['password']),
    )
    db.session.add(user)
    db.session.commit()

    return jsonify({'message': 'Registration successful.'}), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    payload = request.get_json() or {}
    errors = validate_login_data(payload)
    if errors:
        return jsonify({'errors': errors}), 400

    user = User.query.filter_by(email=payload['email']).first()
    if not user or not check_password_hash(user.password_hash, payload['password']):
        return jsonify({'message': 'Invalid credentials.'}), 401

    token = create_access_token(identity=user.id)
    return jsonify({'access_token': token, 'user': {'id': user.id, 'username': user.username, 'email': user.email}}), 200
