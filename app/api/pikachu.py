from flask import request, jsonify
from flask_login import login_required, current_user
from app import db
from app.api import api_bp
from app.models import Pikachu
from app.game_logic import (
    update_pikachu_state, 
    perform_action, 
    check_tmobile_moment,
    random_event_check,
    special_event_check
)


@api_bp.route('/pikachu/status', methods=['GET'])
@login_required
def get_status():
    """Get Pikachu status"""
    pikachu = current_user.pikachu
    
    if not pikachu:
        return jsonify({'error': 'No Pikachu found'}), 404
    
    # Update state before returning
    update_pikachu_state(pikachu)
    
    # Check for random events
    event_triggered, event_data = random_event_check(pikachu)
    special_triggered, special_data = special_event_check(pikachu)
    
    response = {
        'id': pikachu.id,
        'name': pikachu.name,
        'is_alive': pikachu.is_alive,
        'stats': {
            'hunger': pikachu.hunger,
            'energy': pikachu.energy,
            'health': pikachu.health,
            'mood': pikachu.mood,
            'hygiene': pikachu.hygiene
        },
        'pikacoins': pikachu.pikacoins,
        'score': pikachu.score,
        'login_streak': pikachu.login_streak,
        'last_update': pikachu.last_update.isoformat()
    }
    
    if event_triggered:
        response['event'] = event_data
    
    if special_triggered:
        response['special_event'] = special_data
    
    return jsonify(response), 200


@api_bp.route('/pikachu/action', methods=['POST'])
@login_required
def perform_pikachu_action():
    """Perform an action on Pikachu"""
    data = request.get_json()
    
    if not data or 'action' not in data:
        return jsonify({'error': 'Missing action parameter'}), 400
    
    pikachu = current_user.pikachu
    
    if not pikachu:
        return jsonify({'error': 'No Pikachu found'}), 404
    
    # Update state first
    update_pikachu_state(pikachu)
    
    action_type = data['action']
    success, message, reward = perform_action(pikachu, action_type)
    
    if not success:
        return jsonify({'error': message}), 400
    
    # Check for T-Mobile moment after pet action
    tmobile_triggered = False
    tmobile_joke = None
    if action_type == 'pet':
        tmobile_triggered, tmobile_joke = check_tmobile_moment(pikachu)
    
    # Get updated state
    response = {
        'message': message,
        'reward': reward,
        'stats': {
            'hunger': pikachu.hunger,
            'energy': pikachu.energy,
            'health': pikachu.health,
            'mood': pikachu.mood,
            'hygiene': pikachu.hygiene
        },
        'pikacoins': pikachu.pikacoins,
        'score': pikachu.score
    }
    
    if tmobile_triggered:
        response['tmobile_moment'] = {
            'triggered': True,
            'joke': tmobile_joke
        }
    
    return jsonify(response), 200


@api_bp.route('/pikachu/save', methods=['POST'])
@login_required
def save_pikachu():
    """Save Pikachu state (called from frontend localStorage sync)"""
    data = request.get_json()
    pikachu = current_user.pikachu
    
    if not pikachu:
        return jsonify({'error': 'No Pikachu found'}), 404
    
    # Update state
    update_pikachu_state(pikachu)
    
    return jsonify({
        'message': 'Pikachu state saved',
        'timestamp': pikachu.last_update.isoformat()
    }), 200


@api_bp.route('/pikachu/stats', methods=['GET'])
@login_required
def get_stats():
    """Get detailed statistics"""
    pikachu = current_user.pikachu
    
    if not pikachu:
        return jsonify({'error': 'No Pikachu found'}), 404
    
    return jsonify({
        'total_score': pikachu.score,
        'total_pikacoins': pikachu.pikacoins,
        'login_streak': pikachu.login_streak,
        'is_alive': pikachu.is_alive,
        'created_at': current_user.created_at.isoformat()
    }), 200


@api_bp.route('/pikachu/revive', methods=['POST'])
@login_required
def revive_pikachu():
    """Revive dead Pikachu (reset game)"""
    pikachu = current_user.pikachu
    
    if not pikachu:
        return jsonify({'error': 'No Pikachu found'}), 404
    
    if pikachu.is_alive:
        return jsonify({'error': 'Pikachu is already alive'}), 400
    
    # Reset Pikachu
    pikachu.is_alive = True
    pikachu.hunger = 0
    pikachu.energy = 100
    pikachu.health = 100
    pikachu.mood = 100
    pikachu.hygiene = 100
    pikachu.last_update = db.func.now()
    pikachu.last_fed = db.func.now()
    
    db.session.commit()
    
    return jsonify({
        'message': 'Pikachu revived!',
        'pikachu': {
            'name': pikachu.name,
            'is_alive': True
        }
    }), 200
