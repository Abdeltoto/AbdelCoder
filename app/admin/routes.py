import os
import json
import logging
from flask import render_template, redirect, url_for, flash, request, jsonify, send_file, current_app
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.admin import bp
from app.models import User, Template, Field, Submission
from app.forms import LoginForm, UploadPDFForm
from app.services.pdf_service import PDFService
from app.services.ai_service import AIService
from app.services.export_service import ExportService

logger = logging.getLogger(__name__)

@bp.route('/login', methods=['GET', 'POST'])
def login():
    """Admin login page"""
    if current_user.is_authenticated:
        return redirect(url_for('admin.index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page if next_page else url_for('admin.index'))
        else:
            flash('Nom d\'utilisateur ou mot de passe incorrect', 'danger')
    
    return render_template('admin/login.html', form=form)

@bp.route('/logout')
@login_required
def logout():
    """Admin logout"""
    logout_user()
    flash('Vous avez été déconnecté', 'info')
    return redirect(url_for('admin.login'))

@bp.route('/')
@login_required
def index():
    """Admin dashboard - list all templates"""
    templates = Template.query.order_by(Template.created_at.desc()).all()
    return render_template('admin/index.html', templates=templates)

@bp.route('/template/new', methods=['GET', 'POST'])
@login_required
def new_template():
    """Upload new PDF template"""
    form = UploadPDFForm()
    
    if form.validate_on_submit():
        try:
            # Save uploaded file
            pdf_file = form.pdf_file.data
            filename = secure_filename(pdf_file.filename)
            
            # Create unique filename
            from datetime import datetime
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            unique_filename = f"{timestamp}_{filename}"
            
            pdf_path = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
            pdf_file.save(pdf_path)
            
            # Parse PDF
            pdf_data = PDFService.parse_pdf(pdf_path)
            
            # Check field limit
            if len(pdf_data['fields']) > current_app.config['MAX_FIELDS']:
                os.remove(pdf_path)
                flash(f"Trop de champs détectés ({len(pdf_data['fields'])}). Maximum: {current_app.config['MAX_FIELDS']}", 'danger')
                return redirect(url_for('admin.new_template'))
            
            # Create template
            template = Template(
                name=form.name.data,
                pdf_path=pdf_path,
                page_count=pdf_data['page_count']
            )
            db.session.add(template)
            db.session.flush()  # Get template.id
            
            # Create fields
            for idx, field_info in enumerate(pdf_data['fields']):
                field = Field(
                    template_id=template.id,
                    pdf_name=field_info['pdf_name'],
                    field_type=field_info['field_type'],
                    label=field_info['label'],
                    page=field_info['page'],
                    order=idx
                )
                
                # Set options if available
                if field_info.get('options'):
                    field.set_options(field_info['options'])
                
                db.session.add(field)
            
            db.session.commit()
            
            flash(f"PDF importé avec succès. {len(pdf_data['fields'])} champs détectés.", 'success')
            logger.info(f"Template created: {template.id} - {template.name}")
            return redirect(url_for('admin.edit_template', template_id=template.id))
        
        except ValueError as e:
            flash(str(e), 'danger')
        except Exception as e:
            db.session.rollback()
            flash(f"Erreur lors de l'import: {str(e)}", 'danger')
            logger.error(f"Error importing PDF: {str(e)}")
    
    return render_template('admin/new_template.html', form=form)

@bp.route('/template/<int:template_id>/edit', methods=['GET'])
@login_required
def edit_template(template_id):
    """Edit template fields"""
    template = Template.query.get_or_404(template_id)
    fields = Field.query.filter_by(template_id=template_id).order_by(Field.order).all()
    
    ai_enabled = AIService.is_enabled()
    
    return render_template('admin/edit_template.html', 
                         template=template, 
                         fields=fields,
                         ai_enabled=ai_enabled)

@bp.route('/template/<int:template_id>/fields', methods=['POST'])
@login_required
def update_fields(template_id):
    """Update template fields (AJAX endpoint)"""
    template = Template.query.get_or_404(template_id)
    
    try:
        fields_data = request.json.get('fields', [])
        
        for field_data in fields_data:
            field_id = field_data.get('id')
            field = Field.query.get(field_id)
            
            if field and field.template_id == template_id:
                field.label = field_data.get('label', field.label)
                field.field_type = field_data.get('type', field.field_type)
                field.required = field_data.get('required', False)
                
                # Handle options for select/radio
                options_str = field_data.get('options', '')
                if options_str:
                    options_list = [opt.strip() for opt in options_str.split('|') if opt.strip()]
                    field.set_options(options_list)
                else:
                    field.set_options([])
        
        db.session.commit()
        return jsonify({'success': True, 'message': 'Champs mis à jour'})
    
    except Exception as e:
        db.session.rollback()
        logger.error(f"Error updating fields: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 400

@bp.route('/template/<int:template_id>/publish', methods=['POST'])
@login_required
def publish_template(template_id):
    """Publish template"""
    template = Template.query.get_or_404(template_id)
    template.published = True
    db.session.commit()
    
    flash(f"Formulaire '{template.name}' publié !", 'success')
    logger.info(f"Template published: {template.id}")
    return redirect(url_for('admin.edit_template', template_id=template_id))

@bp.route('/template/<int:template_id>/unpublish', methods=['POST'])
@login_required
def unpublish_template(template_id):
    """Unpublish template"""
    template = Template.query.get_or_404(template_id)
    template.published = False
    db.session.commit()
    
    flash(f"Formulaire '{template.name}' dépublié", 'info')
    return redirect(url_for('admin.edit_template', template_id=template_id))

@bp.route('/template/<int:template_id>/delete', methods=['POST'])
@login_required
def delete_template(template_id):
    """Delete template"""
    template = Template.query.get_or_404(template_id)
    
    # Delete PDF file
    if os.path.exists(template.pdf_path):
        os.remove(template.pdf_path)
    
    # Delete submission PDFs
    for submission in template.submissions:
        if submission.pdf_path and os.path.exists(submission.pdf_path):
            os.remove(submission.pdf_path)
    
    db.session.delete(template)
    db.session.commit()
    
    flash(f"Formulaire '{template.name}' supprimé", 'success')
    logger.info(f"Template deleted: {template_id}")
    return redirect(url_for('admin.index'))

@bp.route('/template/<int:template_id>/submissions')
@login_required
def view_submissions(template_id):
    """View template submissions"""
    template = Template.query.get_or_404(template_id)
    submissions = Submission.query.filter_by(template_id=template_id).order_by(Submission.created_at.desc()).all()
    fields = Field.query.filter_by(template_id=template_id).order_by(Field.order).all()
    
    return render_template('admin/submissions.html', 
                         template=template, 
                         submissions=submissions,
                         fields=fields)

@bp.route('/template/<int:template_id>/submissions/export/<format>')
@login_required
def export_submissions(template_id, format):
    """Export submissions as JSON or CSV"""
    template = Template.query.get_or_404(template_id)
    submissions = Submission.query.filter_by(template_id=template_id).order_by(Submission.created_at.desc()).all()
    fields = Field.query.filter_by(template_id=template_id).order_by(Field.order).all()
    
    if format == 'json':
        data = ExportService.export_to_json(submissions)
        
        # Create response
        from flask import Response
        return Response(
            data,
            mimetype='application/json',
            headers={'Content-Disposition': f'attachment;filename={template.name}_submissions.json'}
        )
    
    elif format == 'csv':
        data = ExportService.export_to_csv(submissions, fields)
        
        from flask import Response
        return Response(
            data,
            mimetype='text/csv',
            headers={'Content-Disposition': f'attachment;filename={template.name}_submissions.csv'}
        )
    
    else:
        flash('Format non supporté', 'danger')
        return redirect(url_for('admin.view_submissions', template_id=template_id))

@bp.route('/ai/suggest', methods=['POST'])
@login_required
def ai_suggest():
    """AI suggestion endpoint"""
    if not AIService.is_enabled():
        return jsonify({'success': False, 'error': 'IA non activée'}), 400
    
    try:
        field_name = request.json.get('field_name', '')
        field_type = request.json.get('field_type', 'text')
        
        suggestion = AIService.suggest_field_properties(field_name, field_type)
        
        if suggestion:
            return jsonify({'success': True, 'suggestion': suggestion})
        else:
            return jsonify({'success': False, 'error': 'Impossible d\'obtenir une suggestion'}), 500
    
    except Exception as e:
        logger.error(f"Error in AI suggest: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

