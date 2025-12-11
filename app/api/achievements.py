from flask import jsonify
from flask_login import login_required, current_user
from app.api import api_bp
from app.models import Achievement, User
from app import db


@api_bp.route('/achievements', methods=['GET'])
@login_required
def get_achievements():
    """Get all achievements for current user"""
    achievements = Achievement.query.filter_by(user_id=current_user.id).all()
    
    return jsonify({
        'achievements': [
            {
                'id': a.id,
                'name': a.achievement_name,
                'type': a.achievement_type,
                'unlocked_at': a.unlocked_at.isoformat()
            }
            for a in achievements
        ],
        'total': len(achievements)
    }), 200


@api_bp.route('/leaderboard', methods=['GET'])
def get_leaderboard():
    """Get global leaderboard"""
    # Get top 10 users by Pikachu score
    from app.models import Pikachu
    
    top_pikachus = db.session.query(
        User.username,
        Pikachu.name,
        Pikachu.score,
        Pikachu.is_alive
    ).join(Pikachu).order_by(Pikachu.score.desc()).limit(10).all()
    
    return jsonify({
        'leaderboard': [
            {
                'rank': idx + 1,
                'username': username,
                'pikachu_name': pikachu_name,
                'score': score,
                'is_alive': is_alive
            }
            for idx, (username, pikachu_name, score, is_alive) in enumerate(top_pikachus)
        ]
    }), 200
