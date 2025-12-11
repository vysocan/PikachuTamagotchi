import pytest
from app.game_logic import calculate_hunger, update_pikachu_state, perform_action
from app.models import Pikachu
from datetime import datetime, timedelta


def test_hunger_calculation():
    """Test logarithmic hunger progression"""
    # After 1 hour (60 minutes)
    hunger_1h = calculate_hunger(60)
    assert 10 <= hunger_1h <= 14  # ~12
    
    # After 4 hours (240 minutes)
    hunger_4h = calculate_hunger(240)
    assert 50 <= hunger_4h <= 60  # ~55
    
    # After 8 hours (480 minutes)
    hunger_8h = calculate_hunger(480)
    assert 80 <= hunger_8h <= 90  # ~86
    
    # After 24 hours (1440 minutes)
    hunger_24h = calculate_hunger(1440)
    assert hunger_24h >= 95  # Nearly 100


def test_pikachu_state_update(app, test_user):
    """Test Pikachu state updates over time"""
    with app.app_context():
        pikachu = Pikachu.query.filter_by(user_id=test_user.id).first()
        
        # Initial state
        assert pikachu.is_alive == True
        assert pikachu.energy == 100
        
        # Simulate time passing
        pikachu.last_update = datetime.utcnow() - timedelta(hours=1)
        update_pikachu_state(pikachu)
        
        # Energy should have decreased
        assert pikachu.energy < 100


def test_perform_feed_action(app, test_user):
    """Test feeding Pikachu"""
    with app.app_context():
        pikachu = Pikachu.query.filter_by(user_id=test_user.id).first()
        initial_hunger = pikachu.hunger
        
        success, message, reward = perform_action(pikachu, 'feed')
        
        assert success == True
        assert pikachu.hunger <= initial_hunger
        assert reward['pikacoins_gained'] == 10
        assert reward['score_gained'] == 10


def test_perform_play_action(app, test_user):
    """Test playing with Pikachu"""
    with app.app_context():
        pikachu = Pikachu.query.filter_by(user_id=test_user.id).first()
        initial_mood = pikachu.mood
        initial_energy = pikachu.energy
        
        success, message, reward = perform_action(pikachu, 'play')
        
        assert success == True
        assert pikachu.mood > initial_mood
        assert pikachu.energy < initial_energy


def test_cooldown_system(app, test_user):
    """Test action cooldowns"""
    with app.app_context():
        pikachu = Pikachu.query.filter_by(user_id=test_user.id).first()
        
        # First action should succeed
        success1, _, _ = perform_action(pikachu, 'feed')
        assert success1 == True
        
        # Immediate second action should fail (cooldown)
        success2, message2, _ = perform_action(pikachu, 'feed')
        assert success2 == False
        assert 'Cooldown' in message2


def test_death_condition(app, test_user):
    """Test Pikachu death when hunger reaches 100"""
    with app.app_context():
        pikachu = Pikachu.query.filter_by(user_id=test_user.id).first()
        
        # Simulate 24 hours without feeding
        pikachu.last_fed = datetime.utcnow() - timedelta(hours=24)
        pikachu.last_update = datetime.utcnow() - timedelta(hours=24)
        
        update_pikachu_state(pikachu)
        
        assert pikachu.hunger >= 95
        assert pikachu.is_alive == False


def test_stats_bounds(app, test_user):
    """Test that stats stay within 0-100 bounds"""
    with app.app_context():
        pikachu = Pikachu.query.filter_by(user_id=test_user.id).first()
        
        # Perform multiple actions
        for _ in range(10):
            perform_action(pikachu, 'pet')
        
        # Check all stats are within bounds
        assert 0 <= pikachu.hunger <= 100
        assert 0 <= pikachu.energy <= 100
        assert 0 <= pikachu.health <= 100
        assert 0 <= pikachu.mood <= 100
        assert 0 <= pikachu.hygiene <= 100
