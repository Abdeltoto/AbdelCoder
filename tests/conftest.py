import pytest
import os
import tempfile
from app import create_app, db
from app.models import User, Template, Field

@pytest.fixture
def app():
    """Create application for testing"""
    db_fd, db_path = tempfile.mkstemp()
    
    app = create_app('development')
    app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': f'sqlite:///{db_path}',
        'WTF_CSRF_ENABLED': False,
        'UPLOAD_FOLDER': tempfile.mkdtemp(),
        'OUTPUT_FOLDER': tempfile.mkdtemp(),
    })
    
    with app.app_context():
        db.create_all()
        
        # Create test user
        user = User(username='testadmin')
        user.set_password('testpass')
        db.session.add(user)
        db.session.commit()
    
    yield app
    
    os.close(db_fd)
    os.unlink(db_path)

@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()

@pytest.fixture
def runner(app):
    """Create test CLI runner"""
    return app.test_cli_runner()

@pytest.fixture
def auth_client(client):
    """Create authenticated test client"""
    client.post('/admin/login', data={
        'username': 'testadmin',
        'password': 'testpass'
    })
    return client

