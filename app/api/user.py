from flask import request, jsonify
from flask_login import login_required, current_user
from app import db
from app.api import api_bp


@api_bp.route('/user/profile', methods=['GET'])
@login_required
def get_profile():
    """Get user profile"""
    pikachu = current_user.pikachu
    
    return jsonify({
        'username': current_user.username,
        'created_at': current_user.created_at.isoformat(),
        'pikachu': {
            'name': pikachu.name if pikachu else None,
            'is_alive': pikachu.is_alive if pikachu else False,
            'score': pikachu.score if pikachu else 0,
            'pikacoins': pikachu.pikacoins if pikachu else 0
        }
    }), 200


@api_bp.route('/user/settings', methods=['POST'])
@login_required
def update_settings():
    """Update user settings (stored in localStorage on frontend)"""
    data = request.get_json()
    
    # Settings are stored client-side for now
    # Could be extended to store in database if needed
    
    return jsonify({
        'message': 'Settings updated',
        'settings': data
    }), 200
