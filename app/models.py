from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login_manager
import json

class User(UserMixin, db.Model):
    """Admin user model"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class Template(db.Model):
    """PDF template model"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    pdf_path = db.Column(db.String(500), nullable=False)
    page_count = db.Column(db.Integer, default=1)
    published = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    fields = db.relationship('Field', backref='template', lazy=True, cascade='all, delete-orphan')
    submissions = db.relationship('Submission', backref='template', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Template {self.name}>'

class Field(db.Model):
    """Form field model"""
    id = db.Column(db.Integer, primary_key=True)
    template_id = db.Column(db.Integer, db.ForeignKey('template.id'), nullable=False)
    pdf_name = db.Column(db.String(200), nullable=False)  # Original PDF field name
    field_type = db.Column(db.String(50), nullable=False)  # text, number, email, date, checkbox, radio, select
    label = db.Column(db.String(200), nullable=False)
    required = db.Column(db.Boolean, default=False)
    options_json = db.Column(db.Text, nullable=True)  # JSON for select/radio options
    page = db.Column(db.Integer, default=1)
    order = db.Column(db.Integer, default=0)  # For ordering fields in form
    
    def get_options(self):
        """Get options as list"""
        if self.options_json:
            try:
                return json.loads(self.options_json)
            except:
                return []
        return []
    
    def set_options(self, options_list):
        """Set options from list"""
        if options_list:
            self.options_json = json.dumps(options_list)
        else:
            self.options_json = None
    
    def __repr__(self):
        return f'<Field {self.label} ({self.field_type})>'

class Submission(db.Model):
    """Form submission model"""
    id = db.Column(db.Integer, primary_key=True)
    template_id = db.Column(db.Integer, db.ForeignKey('template.id'), nullable=False)
    data_json = db.Column(db.Text, nullable=False)  # JSON of submitted data
    pdf_path = db.Column(db.String(500), nullable=True)  # Path to filled PDF
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    ip_address = db.Column(db.String(50), nullable=True)
    
    def get_data(self):
        """Get submission data as dict"""
        try:
            return json.loads(self.data_json)
        except:
            return {}
    
    def set_data(self, data_dict):
        """Set submission data from dict"""
        self.data_json = json.dumps(data_dict, ensure_ascii=False)
    
    def __repr__(self):
        return f'<Submission {self.id} for Template {self.template_id}>'

