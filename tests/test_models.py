import pytest
from app.models import User, Template, Field, Submission
from app import db

def test_user_password_hashing(app):
    """Test user password hashing"""
    with app.app_context():
        user = User(username='test')
        user.set_password('password123')
        
        assert user.password_hash is not None
        assert user.password_hash != 'password123'
        assert user.check_password('password123')
        assert not user.check_password('wrongpassword')

def test_template_creation(app):
    """Test template creation"""
    with app.app_context():
        template = Template(
            name='Test Form',
            pdf_path='/test/path.pdf',
            page_count=2
        )
        db.session.add(template)
        db.session.commit()
        
        assert template.id is not None
        assert template.name == 'Test Form'
        assert template.published == False

def test_field_options(app):
    """Test field options handling"""
    with app.app_context():
        template = Template(name='Test', pdf_path='/test.pdf')
        db.session.add(template)
        db.session.flush()
        
        field = Field(
            template_id=template.id,
            pdf_name='test_field',
            field_type='select',
            label='Test Field'
        )
        
        # Set options
        field.set_options(['Option 1', 'Option 2', 'Option 3'])
        assert field.options_json is not None
        
        # Get options
        options = field.get_options()
        assert len(options) == 3
        assert 'Option 1' in options

def test_submission_data(app):
    """Test submission data handling"""
    with app.app_context():
        template = Template(name='Test', pdf_path='/test.pdf')
        db.session.add(template)
        db.session.flush()
        
        submission = Submission(template_id=template.id)
        
        # Set data
        data = {'field1': 'value1', 'field2': 'value2'}
        submission.set_data(data)
        
        # Get data
        retrieved = submission.get_data()
        assert retrieved['field1'] == 'value1'
        assert retrieved['field2'] == 'value2'

