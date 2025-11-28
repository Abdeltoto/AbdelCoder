import os
import logging
from datetime import datetime, timedelta
from flask import render_template, request, jsonify, send_file, flash, redirect, url_for, current_app
from app import db
from app.public import bp
from app.models import Template, Field, Submission
from app.services.pdf_service import PDFService
from app.services.validator import FormValidator

logger = logging.getLogger(__name__)

# Simple in-memory rate limiting (for production, use Redis)
submission_tracker = {}

def check_rate_limit(ip_address, template_id, limit=5, window_minutes=10):
    """Check if IP has exceeded submission rate limit"""
    if not current_app.config.get('RATELIMIT_ENABLED', True):
        return True
    
    key = f"{ip_address}:{template_id}"
    now = datetime.now()
    
    # Clean old entries
    if key in submission_tracker:
        submission_tracker[key] = [
            timestamp for timestamp in submission_tracker[key]
            if now - timestamp < timedelta(minutes=window_minutes)
        ]
    else:
        submission_tracker[key] = []
    
    # Check limit
    if len(submission_tracker[key]) >= limit:
        return False
    
    # Add current submission
    submission_tracker[key].append(now)
    return True

@bp.route('/')
def index():
    """Public home page"""
    return render_template('public/index.html')

@bp.route('/f/<int:template_id>')
def form(template_id):
    """Display public form"""
    template = Template.query.get_or_404(template_id)
    
    if not template.published:
        flash('Ce formulaire n\'est pas disponible', 'warning')
        return redirect(url_for('public.index'))
    
    fields = Field.query.filter_by(template_id=template_id).order_by(Field.order).all()
    
    # Group fields by page
    fields_by_page = {}
    for field in fields:
        page = field.page
        if page not in fields_by_page:
            fields_by_page[page] = []
        fields_by_page[page].append(field)
    
    return render_template('public/form.html', 
                         template=template, 
                         fields=fields,
                         fields_by_page=fields_by_page,
                         page_count=template.page_count)

@bp.route('/f/<int:template_id>/submit', methods=['POST'])
def submit_form(template_id):
    """Handle form submission"""
    template = Template.query.get_or_404(template_id)
    
    if not template.published:
        return jsonify({'success': False, 'error': 'Formulaire non disponible'}), 403
    
    # Rate limiting
    ip_address = request.remote_addr
    if not check_rate_limit(ip_address, template_id):
        return jsonify({
            'success': False, 
            'error': 'Trop de soumissions. Veuillez réessayer plus tard.'
        }), 429
    
    try:
        # Get form data
        form_data = request.json if request.is_json else request.form.to_dict()
        
        # Get fields
        fields = Field.query.filter_by(template_id=template_id).all()
        
        # Validate
        is_valid, errors = FormValidator.validate_submission(fields, form_data)
        
        if not is_valid:
            return jsonify({'success': False, 'errors': errors}), 400
        
        # Create submission
        submission = Submission(template_id=template_id, ip_address=ip_address)
        submission.set_data(form_data)
        db.session.add(submission)
        db.session.flush()  # Get submission.id
        
        # Generate filled PDF
        output_filename = f"submission_{submission.id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        output_path = os.path.join(current_app.config['OUTPUT_FOLDER'], output_filename)
        
        # Map field labels back to PDF field names
        pdf_field_data = {}
        for field in fields:
            value = form_data.get(field.pdf_name, '')
            
            # Handle checkboxes - pypdf expects specific values
            if field.field_type == 'checkbox':
                # For checkboxes, pypdf typically expects '/Yes' or '/Off'
                pdf_field_data[field.pdf_name] = '/Yes' if value else '/Off'
            else:
                pdf_field_data[field.pdf_name] = str(value) if value else ''
        
        # Fill PDF
        PDFService.fill_pdf(template.pdf_path, output_path, pdf_field_data)
        
        submission.pdf_path = output_path
        db.session.commit()
        
        logger.info(f"Submission created: {submission.id} for template {template_id}")
        
        return jsonify({
            'success': True,
            'submission_id': submission.id,
            'download_url': url_for('public.download_pdf', 
                                   template_id=template_id, 
                                   submission_id=submission.id)
        })
    
    except Exception as e:
        db.session.rollback()
        logger.error(f"Error processing submission: {str(e)}")
        return jsonify({'success': False, 'error': 'Erreur lors du traitement du formulaire'}), 500

@bp.route('/f/<int:template_id>/pdf/<int:submission_id>')
def download_pdf(template_id, submission_id):
    """Download filled PDF"""
    submission = Submission.query.get_or_404(submission_id)
    
    if submission.template_id != template_id:
        return "Non autorisé", 403
    
    if not submission.pdf_path or not os.path.exists(submission.pdf_path):
        flash('PDF non disponible', 'danger')
        return redirect(url_for('public.form', template_id=template_id))
    
    return send_file(
        submission.pdf_path,
        as_attachment=True,
        download_name=f"formulaire_rempli_{submission.id}.pdf",
        mimetype='application/pdf'
    )

@bp.route('/f/<int:template_id>/preview')
def preview_pdf(template_id):
    """Preview original PDF (for debugging)"""
    template = Template.query.get_or_404(template_id)
    
    if not os.path.exists(template.pdf_path):
        return "PDF non trouvé", 404
    
    return send_file(template.pdf_path, mimetype='application/pdf')

