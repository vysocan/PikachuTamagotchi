import pytest
import json


def test_register_user(client):
    """Test user registration"""
    response = client.post('/api/auth/register', 
        data=json.dumps({
            'username': 'newuser',
            'password': 'password123',
            'pikachu_name': 'MyPikachu'
        }),
        content_type='application/json'
    )
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['user']['username'] == 'newuser'
    assert 'pikachu' in data


def test_register_duplicate_user(client, test_user):
    """Test registering duplicate username"""
    response = client.post('/api/auth/register',
        data=json.dumps({
            'username': 'testuser',
            'password': 'password123'
        }),
        content_type='application/json'
    )
    
    assert response.status_code == 409


def test_login_success(client, test_user):
    """Test successful login"""
    response = client.post('/api/auth/login',
        data=json.dumps({
            'username': 'testuser',
            'password': 'password123'
        }),
        content_type='application/json'
    )
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['message'] == 'Login successful'


def test_login_invalid_credentials(client, test_user):
    """Test login with invalid credentials"""
    response = client.post('/api/auth/login',
        data=json.dumps({
            'username': 'testuser',
            'password': 'wrongpassword'
        }),
        content_type='application/json'
    )
    
    assert response.status_code == 401


def test_logout(client, test_user):
    """Test logout"""
    # Login first
    client.post('/api/auth/login',
        data=json.dumps({
            'username': 'testuser',
            'password': 'password123'
        }),
        content_type='application/json'
    )
    
    # Then logout
    response = client.post('/api/auth/logout')
    assert response.status_code == 200
