import re
from datetime import datetime

class FormValidator:
    """Service for validating form submissions"""
    
    @staticmethod
    def validate_submission(fields, data):
        """
        Validate submitted data against field definitions
        Returns: (is_valid, errors_dict)
        """
        errors = {}
        
        for field in fields:
            field_name = field.pdf_name
            value = data.get(field_name, '')
            
            # Check required
            if field.required and not value:
                errors[field_name] = f"{field.label} est requis"
                continue
            
            # Skip validation if empty and not required
            if not value:
                continue
            
            # Type-specific validation
            if field.field_type == 'email':
                if not FormValidator._is_valid_email(value):
                    errors[field_name] = f"{field.label} doit être une adresse email valide"
            
            elif field.field_type == 'number':
                if not FormValidator._is_valid_number(value):
                    errors[field_name] = f"{field.label} doit être un nombre"
            
            elif field.field_type == 'date':
                if not FormValidator._is_valid_date(value):
                    errors[field_name] = f"{field.label} doit être une date valide (YYYY-MM-DD)"
            
            elif field.field_type in ['select', 'radio']:
                options = field.get_options()
                if options and value not in options:
                    errors[field_name] = f"{field.label} : valeur non valide"
        
        is_valid = len(errors) == 0
        return is_valid, errors
    
    @staticmethod
    def _is_valid_email(email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def _is_valid_number(value):
        """Validate number format"""
        try:
            float(value)
            return True
        except ValueError:
            return False
    
    @staticmethod
    def _is_valid_date(value):
        """Validate date format (YYYY-MM-DD)"""
        try:
            datetime.strptime(value, '%Y-%m-%d')
            return True
        except ValueError:
            return False

