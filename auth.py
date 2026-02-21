from flask import Blueprint, request, jsonify, current_app
from app.extensions import db
from app.models.user import User
from app.services.auth_service import generate_token, authenticate_user
from app.services.user_service import create_user, get_user_by_email, get_user_by_username
from app.utils.validators import validate_email, validate_password, validate_username

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        required_fields = ['username', 'email', 'password']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Validate username
        is_valid, msg = validate_username(data['username'])
        if not is_valid:
            return jsonify({'error': msg}), 400
        
        # Validate email
        if not validate_email(data['email']):
            return jsonify({'error': 'Invalid email format'}), 400
        
        # Validate password
        is_valid, msg = validate_password(data['password'])
        if not is_valid:
            return jsonify({'error': msg}), 400
        
        # Check if user exists
        if get_user_by_email(data['email']):
            return jsonify({'error': 'Email already registered'}), 400
        
        if get_user_by_username(data['username']):
            return jsonify({'error': 'Username already taken'}), 400
        
        # Create user
        user = create_user(
        username=data['username'],
        email=data['email'],
        password=data['password']  # Will be hashed in user_service.py
        )
        
        return jsonify({
            'message': 'User created successfully',
            'user_id': user.id
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        if 'email' not in data or 'password' not in data:
            return jsonify({'error': 'Email and password required'}), 400
        
        # Authenticate user
        user = authenticate_user(data['email'], data['password'])
        
        if not user:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        # Generate token
        token = generate_token(user.id)
        
        return jsonify({
            'token': token,
            'user_id': user.id,
            'username': user.username
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500