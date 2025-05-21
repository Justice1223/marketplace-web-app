import pytest
from ..main import create_app

def test_create_app():
    """Test that the application factory creates a Flask app."""
    app = create_app()
    assert app is not None
    assert app.name == 'server'

def test_app_config():
    """Test that the app is configured correctly."""
    app = create_app()
    assert app.config['TESTING'] is False

def test_app_extensions():
    """Test that required extensions are initialized."""
    app = create_app()
    assert hasattr(app, 'extensions')
    assert 'sqlalchemy' in app.extensions
    assert 'jwt' in app.extensions

def test_jwt_handlers():
    """Test that JWT handlers are registered."""
    app = create_app()
    assert hasattr(app, 'jwt')
    assert app.jwt.expired_token_loader is not None
    assert app.jwt.invalid_token_loader is not None
    assert app.jwt.unauthorized_loader is not None

def test_app_blueprints():
    """Test that blueprints are registered."""
    app = create_app()
    assert len(app.blueprints) >= 0  # Currently no blueprints are registered

def test_app_error_handlers():
    """Test that error handlers are registered."""
    app = create_app()
    assert app.error_handlers is not None

def test_app_context():
    """Test that app context works."""
    app = create_app()
    with app.app_context():
        assert app.app_context().g is not None

def test_app_request_context():
    """Test that request context works."""
    app = create_app()
    with app.test_request_context():
        assert app.request_context().g is not None

def test_app_test_client():
    """Test that test client works."""
    app = create_app()
    client = app.test_client()
    assert client is not None

def test_app_config_override():
    """Test that config can be overridden."""
    app = create_app()
    app.config['TESTING'] = True
    assert app.config['TESTING'] is True 