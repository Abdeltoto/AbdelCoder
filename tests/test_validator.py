import pytest
from app.models import Field
from app.services.validator import FormValidator

def test_validate_required_fields():
    """Test required field validation"""
    fields = [
        Field(pdf_name='name', label='Name', field_type='text', required=True),
        Field(pdf_name='email', label='Email', field_type='email', required=False)
    ]
    
    # Missing required field
    data = {'email': 'test@example.com'}
    is_valid, errors = FormValidator.validate_submission(fields, data)
    
    assert not is_valid
    assert 'name' in errors

def test_validate_email():
    """Test email validation"""
    fields = [
        Field(pdf_name='email', label='Email', field_type='email', required=True)
    ]
    
    # Invalid email
    data = {'email': 'notanemail'}
    is_valid, errors = FormValidator.validate_submission(fields, data)
    
    assert not is_valid
    assert 'email' in errors
    
    # Valid email
    data = {'email': 'test@example.com'}
    is_valid, errors = FormValidator.validate_submission(fields, data)
    
    assert is_valid
    assert len(errors) == 0

def test_validate_number():
    """Test number validation"""
    fields = [
        Field(pdf_name='age', label='Age', field_type='number', required=True)
    ]
    
    # Invalid number
    data = {'age': 'not a number'}
    is_valid, errors = FormValidator.validate_submission(fields, data)
    
    assert not is_valid
    assert 'age' in errors
    
    # Valid number
    data = {'age': '25'}
    is_valid, errors = FormValidator.validate_submission(fields, data)
    
    assert is_valid

def test_validate_date():
    """Test date validation"""
    fields = [
        Field(pdf_name='birthdate', label='Birth Date', field_type='date', required=True)
    ]
    
    # Invalid date
    data = {'birthdate': '2023-13-01'}  # Invalid month
    is_valid, errors = FormValidator.validate_submission(fields, data)
    
    assert not is_valid
    
    # Valid date
    data = {'birthdate': '2023-01-15'}
    is_valid, errors = FormValidator.validate_submission(fields, data)
    
    assert is_valid

def test_email_validation_helper():
    """Test email validation helper"""
    assert FormValidator._is_valid_email('test@example.com')
    assert FormValidator._is_valid_email('user.name+tag@example.co.uk')
    assert not FormValidator._is_valid_email('notanemail')
    assert not FormValidator._is_valid_email('@example.com')
    assert not FormValidator._is_valid_email('test@')

def test_number_validation_helper():
    """Test number validation helper"""
    assert FormValidator._is_valid_number('123')
    assert FormValidator._is_valid_number('123.45')
    assert FormValidator._is_valid_number('-99')
    assert not FormValidator._is_valid_number('abc')
    assert not FormValidator._is_valid_number('12.34.56')

def test_date_validation_helper():
    """Test date validation helper"""
    assert FormValidator._is_valid_date('2023-01-15')
    assert FormValidator._is_valid_date('2000-12-31')
    assert not FormValidator._is_valid_date('2023-13-01')
    assert not FormValidator._is_valid_date('2023-01-32')
    assert not FormValidator._is_valid_date('15/01/2023')

