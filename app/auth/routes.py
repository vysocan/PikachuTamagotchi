from flask import request, jsonify, session
from flask_login import login_user, logout_user, current_user
from app import db
from app.auth import auth_bp
from app.models import User, Pikachu


@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({'error': 'Missing username or password'}), 400
    
    username = data['username']
    password = data['password']
    
    # Check if user already exists
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'Username already exists'}), 409
    
    # Create new user
    user = User(username=username)
    user.set_password(password)
    db.session.add(user)
    db.session.flush()
    
    # Create Pikachu for the user
    pikachu = Pikachu(
        user_id=user.id,
        name=data.get('pikachu_name', 'Pikachu')
    )
    db.session.add(pikachu)
    db.session.commit()
    
    # Auto login
    login_user(user)
    
    return jsonify({
        'message': 'User registered successfully',
        'user': {
            'id': user.id,
            'username': user.username
        },
        'pikachu': {
            'id': pikachu.id,
            'name': pikachu.name
        }
    }), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({'error': 'Missing username or password'}), 400
    
    user = User.query.filter_by(username=data['username']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Invalid username or password'}), 401
    
    login_user(user, remember=True)
    
    return jsonify({
        'message': 'Login successful',
        'user': {
            'id': user.id,
            'username': user.username
        }
    }), 200


@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout user"""
    logout_user()
    return jsonify({'message': 'Logout successful'}), 200


@auth_bp.route('/status', methods=['GET'])
def status():
    """Check authentication status"""
    if current_user.is_authenticated:
        return jsonify({
            'authenticated': True,
            'user': {
                'id': current_user.id,
                'username': current_user.username
            }
        }), 200
    
    return jsonify({'authenticated': False}), 200
