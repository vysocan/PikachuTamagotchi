from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login_manager


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


class User(UserMixin, db.Model):
    """User model"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    pikachu = db.relationship('Pikachu', backref='owner', uselist=False, cascade='all, delete-orphan')
    achievements = db.relationship('Achievement', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    minigame_scores = db.relationship('MinigameScore', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check password against hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class Pikachu(db.Model):
    """Pikachu model - virtual pet"""
    __tablename__ = 'pikachus'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(80), default='Pikachu')
    
    # Stats (0-100)
    hunger = db.Column(db.Integer, default=0)
    energy = db.Column(db.Integer, default=100)
    health = db.Column(db.Integer, default=100)
    mood = db.Column(db.Integer, default=100)
    hygiene = db.Column(db.Integer, default=100)
    
    # Currency and score
    pikacoins = db.Column(db.Integer, default=0)
    score = db.Column(db.Integer, default=0)
    
    # State tracking
    last_update = db.Column(db.DateTime, default=datetime.utcnow)
    last_fed = db.Column(db.DateTime, default=datetime.utcnow)
    is_alive = db.Column(db.Boolean, default=True)
    
    # Cooldowns (timestamps)
    last_feed_action = db.Column(db.DateTime, nullable=True)
    last_sleep_action = db.Column(db.DateTime, nullable=True)
    last_play_action = db.Column(db.DateTime, nullable=True)
    last_pet_action = db.Column(db.DateTime, nullable=True)
    last_shower_action = db.Column(db.DateTime, nullable=True)
    last_heal_action = db.Column(db.DateTime, nullable=True)
    last_sing_action = db.Column(db.DateTime, nullable=True)
    
    # Special counters
    pet_streak = db.Column(db.Integer, default=0)  # For T-Mobile moments
    last_pet_time = db.Column(db.DateTime, nullable=True)
    
    # Streaks
    login_streak = db.Column(db.Integer, default=0)
    last_login = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Pikachu {self.name} (User: {self.user_id})>'


class Achievement(db.Model):
    """Achievement model"""
    __tablename__ = 'achievements'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    achievement_name = db.Column(db.String(100), nullable=False)
    achievement_type = db.Column(db.String(50))  # milestone, score, streak, secret
    unlocked_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Achievement {self.achievement_name} (User: {self.user_id})>'


class MinigameScore(db.Model):
    """Minigame score tracking"""
    __tablename__ = 'minigame_scores'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    game_type = db.Column(db.String(50), nullable=False)  # code_challenge, memory, feed
    score = db.Column(db.Integer, default=0)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<MinigameScore {self.game_type}: {self.score}>'
