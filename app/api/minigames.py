from flask import request, jsonify
from flask_login import login_required, current_user
from app import db
from app.api import api_bp
from app.models import MinigameScore
import random


@api_bp.route('/minigame/start', methods=['POST'])
@login_required
def start_minigame():
    """Start a minigame"""
    data = request.get_json()
    
    if not data or 'game_type' not in data:
        return jsonify({'error': 'Missing game_type parameter'}), 400
    
    game_type = data['game_type']
    
    if game_type not in ['code_challenge', 'memory', 'feed']:
        return jsonify({'error': 'Invalid game type'}), 400
    
    # Generate game data based on type
    game_data = {}
    
    if game_type == 'code_challenge':
        game_data = {
            'challenge': 'Feed Pikachu',
            'blocks': ['pikachu', 'feed', 'sleep', 'play'],
            'correct_sequence': ['pikachu', 'feed'],
            'time_limit': 90
        }
    
    elif game_type == 'memory':
        sequence_length = random.randint(3, 6)
        sequence = [random.randint(1, 4) for _ in range(sequence_length)]
        game_data = {
            'sequence': sequence,
            'sequence_length': sequence_length
        }
    
    elif game_type == 'feed':
        game_data = {
            'duration': 60,
            'falling_speed': 2
        }
    
    return jsonify({
        'game_type': game_type,
        'game_data': game_data
    }), 200


@api_bp.route('/minigame/submit', methods=['POST'])
@login_required
def submit_minigame():
    """Submit minigame score"""
    data = request.get_json()
    
    if not data or 'game_type' not in data or 'score' not in data:
        return jsonify({'error': 'Missing required parameters'}), 400
    
    game_type = data['game_type']
    score = data['score']
    
    pikachu = current_user.pikachu
    
    # Calculate rewards based on game type
    rewards = {
        'code_challenge': {'pikacoins': 25, 'score_bonus': 100},
        'memory': {'pikacoins': 15, 'score_bonus': score},
        'feed': {'pikacoins': 10, 'score_bonus': score}
    }
    
    if game_type in rewards:
        reward = rewards[game_type]
        pikachu.pikacoins += reward['pikacoins']
        pikachu.score += reward['score_bonus']
        pikachu.energy = min(100, pikachu.energy + 20)
        
        # Save minigame score
        minigame_score = MinigameScore(
            user_id=current_user.id,
            game_type=game_type,
            score=score
        )
        db.session.add(minigame_score)
        db.session.commit()
        
        return jsonify({
            'message': 'Score submitted successfully',
            'rewards': {
                'pikacoins': reward['pikacoins'],
                'score': reward['score_bonus']
            },
            'total_pikacoins': pikachu.pikacoins,
            'total_score': pikachu.score
        }), 200
    
    return jsonify({'error': 'Invalid game type'}), 400
