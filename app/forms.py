from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileRequired, FileAllowed
from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Length

class LoginForm(FlaskForm):
    """Admin login form"""
    username = StringField('Nom d\'utilisateur', validators=[DataRequired()])
    password = PasswordField('Mot de passe', validators=[DataRequired()])
    submit = SubmitField('Se connecter')

class UploadPDFForm(FlaskForm):
    """PDF upload form"""
    name = StringField('Nom du formulaire', validators=[DataRequired(), Length(max=200)])
    pdf_file = FileField('Fichier PDF', validators=[
        FileRequired(),
        FileAllowed(['pdf'], 'Seuls les fichiers PDF sont acceptés')
    ])
    submit = SubmitField('Importer')

class EditFieldForm(FlaskForm):
    """Single field edit form (not used with WTForms, just for validation reference)"""
    pass

