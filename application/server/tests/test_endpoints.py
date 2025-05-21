import pytest
import json
from flask import url_for
from ..main import create_app

def test_health_check(client):
    """Test the health check endpoint."""
    response = client.get('/api/health')
    assert response.status_code == 200
    assert response.json['status'] == 'healthy'

def test_register_endpoint(client):
    """Test the registration endpoint."""
    test_user = {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'testpass123'
    }
    response = client.post('/api/auth/register',
                          data=json.dumps(test_user),
                          content_type='application/json')
    assert response.status_code in [200, 201]

def test_login_endpoint(client):
    """Test the login endpoint."""
    login_data = {
        'username': 'testuser',
        'password': 'testpass123'
    }
    response = client.post('/api/auth/login',
                          data=json.dumps(login_data),
                          content_type='application/json')
    assert response.status_code == 200
    assert 'access_token' in response.json

def test_whoami_endpoint(client):
    """Test the whoami endpoint."""
    # First login to get token
    login_data = {
        'username': 'testuser',
        'password': 'testpass123'
    }
    login_response = client.post('/api/auth/login',
                               data=json.dumps(login_data),
                               content_type='application/json')
    token = login_response.json['access_token']
    
    # Test whoami with token
    response = client.get('/api/auth/whoami',
                         headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200

def test_get_all_categories(client):
    """Test getting all categories."""
    response = client.get('/api/categories')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_get_category_by_id(client):
    """Test getting a specific category."""
    response = client.get('/api/categories/1')
    assert response.status_code == 200

def test_get_all_locations(client):
    """Test getting all locations."""
    response = client.get('/api/location/all')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_get_location_by_id(client):
    """Test getting a specific location."""
    response = client.get('/api/location/1')
    assert response.status_code == 200

def test_create_listing(client):
    """Test creating a new listing."""
    # First login to get token
    login_data = {
        'username': 'testuser',
        'password': 'testpass123'
    }
    login_response = client.post('/api/auth/login',
                               data=json.dumps(login_data),
                               content_type='application/json')
    token = login_response.json['access_token']
    
    # Create test listing
    test_listing = {
        'title': 'Test Listing',
        'description': 'Test Description',
        'price': 100.00,
        'category_id': 1,
        'location_id': 1
    }
    response = client.post('/api/listing',
                          data=json.dumps(test_listing),
                          content_type='application/json',
                          headers={'Authorization': f'Bearer {token}'})
    assert response.status_code in [200, 201]

def test_get_listing(client):
    """Test getting a specific listing."""
    response = client.get('/api/listing/1')
    assert response.status_code == 200

def test_get_listings_for_user(client):
    """Test getting listings for a specific user."""
    response = client.get('/api/listing/user/1')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_search_endpoint(client):
    """Test the search endpoint."""
    response = client.get('/api/search?query=test')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_message_endpoints(client):
    """Test message-related endpoints."""
    # First login to get token
    login_data = {
        'username': 'testuser',
        'password': 'testpass123'
    }
    login_response = client.post('/api/auth/login',
                               data=json.dumps(login_data),
                               content_type='application/json')
    token = login_response.json['access_token']
    
    # Test creating a message
    test_message = {
        'recipient_id': 2,
        'content': 'Test message'
    }
    response = client.post('/api/message',
                          data=json.dumps(test_message),
                          content_type='application/json',
                          headers={'Authorization': f'Bearer {token}'})
    assert response.status_code in [200, 201]
    
    # Test getting messages for user
    response = client.get('/api/message/user/1',
                         headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200
    assert isinstance(response.json, list)
    
    # Test getting messages from user
    response = client.get('/api/message/user/from/1',
                         headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_logout_endpoint(client):
    """Test the logout endpoint."""
    # First login to get token
    login_data = {
        'username': 'testuser',
        'password': 'testpass123'
    }
    login_response = client.post('/api/auth/login',
                               data=json.dumps(login_data),
                               content_type='application/json')
    token = login_response.json['access_token']
    
    # Test logout
    response = client.get('/api/auth/logout',
                         headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200 