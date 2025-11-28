import pytest
from app.models import Template, Field
from app import db

def test_login_page(client):
    """Test login page loads"""
    response = client.get('/admin/login')
    assert response.status_code == 200
    assert b'Administration' in response.data

def test_login_success(client):
    """Test successful login"""
    response = client.post('/admin/login', data={
        'username': 'testadmin',
        'password': 'testpass'
    }, follow_redirects=True)
    
    assert response.status_code == 200

def test_login_failure(client):
    """Test failed login"""
    response = client.post('/admin/login', data={
        'username': 'wrong',
        'password': 'wrong'
    })
    
    assert b'incorrect' in response.data.lower() or b'invalide' in response.data.lower()

def test_admin_index_requires_auth(client):
    """Test admin index requires authentication"""
    response = client.get('/admin/')
    assert response.status_code == 302  # Redirect to login

def test_admin_index_authenticated(auth_client):
    """Test admin index when authenticated"""
    response = auth_client.get('/admin/')
    assert response.status_code == 200
    assert b'formulaires' in response.data.lower() or b'Formulaires' in response.data

def test_public_index(client):
    """Test public index page"""
    response = client.get('/')
    assert response.status_code == 200

def test_form_not_published(client, app):
    """Test form page when not published"""
    with app.app_context():
        template = Template(name='Test', pdf_path='/test.pdf', published=False)
        db.session.add(template)
        db.session.commit()
        template_id = template.id
    
    response = client.get(f'/f/{template_id}')
    assert response.status_code == 302 or b'pas disponible' in response.data.lower()

def test_form_published(client, app):
    """Test form page when published"""
    with app.app_context():
        template = Template(name='Test Form', pdf_path='/test.pdf', published=True)
        db.session.add(template)
        db.session.flush()
        
        field = Field(
            template_id=template.id,
            pdf_name='test_field',
            field_type='text',
            label='Test Field'
        )
        db.session.add(field)
        db.session.commit()
        template_id = template.id
    
    response = client.get(f'/f/{template_id}')
    assert response.status_code == 200
    assert b'Test Form' in response.data

