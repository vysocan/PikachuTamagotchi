import pytest
import json
from flask_login import login_user


def login_test_user(client, test_user):
    """Helper to login test user"""
    response = client.post('/api/auth/login',
        data=json.dumps({
            'username': 'testuser',
            'password': 'password123'
        }),
        content_type='application/json'
    )
    return response


def test_get_pikachu_status(client, test_user):
    """Test getting Pikachu status"""
    login_test_user(client, test_user)
    
    response = client.get('/api/pikachu/status')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert 'stats' in data
    assert 'pikacoins' in data
    assert 'score' in data


def test_perform_action_feed(client, test_user):
    """Test feed action"""
    login_test_user(client, test_user)
    
    response = client.post('/api/pikachu/action',
        data=json.dumps({'action': 'feed'}),
        content_type='application/json'
    )
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'stats' in data
    assert 'reward' in data


def test_invalid_action(client, test_user):
    """Test invalid action"""
    login_test_user(client, test_user)
    
    response = client.post('/api/pikachu/action',
        data=json.dumps({'action': 'invalid_action'}),
        content_type='application/json'
    )
    
    assert response.status_code == 400


def test_get_achievements(client, test_user):
    """Test getting achievements"""
    login_test_user(client, test_user)
    
    response = client.get('/api/achievements')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert 'achievements' in data
    assert isinstance(data['achievements'], list)


def test_leaderboard(client, test_user):
    """Test leaderboard endpoint"""
    response = client.get('/api/leaderboard')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert 'leaderboard' in data
    assert isinstance(data['leaderboard'], list)
